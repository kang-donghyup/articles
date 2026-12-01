import gzip
import hashlib
import http.client
import sys
import tarfile
import time
from pathlib import PurePosixPath
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen


def sha256(stream):
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(65536), b""):
        digest.update(chunk)
    return digest.hexdigest()


def read_artifact(archive):
    expected = {}

    with tarfile.open(archive, "r:*") as tar:
        for member in tar:
            if member.isdir():
                continue

            path = PurePosixPath(member.name)

            if (
                not member.isfile()
                or path.is_absolute()
                or ".." in path.parts
            ):
                raise ValueError(
                    f"Unexpected artifact entry: {member.name}"
                )

            name = path.as_posix()

            if name in expected:
                raise ValueError(f"Duplicate artifact entry: {name}")

            with tar.extractfile(member) as stream:
                expected[name] = sha256(stream)

    if "index.html" not in expected:
        raise ValueError("Missing home page in deployment artifact")

    return expected


def public_url(base, name):
    if name == "index.html" or name.endswith("/index.html"):
        name = name[:-len("index.html")]

    return base.rstrip("/") + "/" + quote(name, safe="/")


def check(base, name, expected_hash, timeout):
    url = public_url(base, name)

    request = Request(
        url,
        headers={
            "User-Agent": "Pages-Deployment-Verification/1.0",
            "Accept-Encoding": "identity",
        },
    )

    try:
        response = urlopen(request, timeout=timeout)
    except HTTPError as error:
        if name != "404.html" or error.code != 404:
            error.close()
            raise

        response = error

    with response:
        if response.status != 200 and not (
            name == "404.html" and response.status == 404
        ):
            raise ValueError(f"HTTP {response.status}")

        if response.geturl() != url:
            raise ValueError(
                f"Unexpected redirect to {response.geturl()}"
            )

        mime = response.headers.get_content_type()

        if name.endswith(".html") and mime != "text/html":
            raise ValueError(
                f"Unexpected HTML content type: {mime}"
            )

        if name.endswith(".css") and mime != "text/css":
            raise ValueError(
                f"Unexpected CSS content type: {mime}"
            )

        encoding = response.headers.get(
            "Content-Encoding", "identity"
        ).lower()

        if encoding == "gzip":
            with gzip.GzipFile(fileobj=response) as stream:
                actual_hash = sha256(stream)
        elif encoding in ("", "identity"):
            actual_hash = sha256(response)
        else:
            raise ValueError(
                f"Unexpected content encoding: {encoding}"
            )

        if actual_hash != expected_hash:
            raise ValueError(
                "SHA-256 mismatch (stale or different content)"
            )


def verify(base, expected, max_wait=600, interval=15):
    pending = dict(expected)
    failures = {}
    deadline = time.monotonic() + max_wait

    while pending:
        for name, digest in list(pending.items()):
            remaining = deadline - time.monotonic()

            if remaining <= 0:
                break

            try:
                check(
                    base,
                    name,
                    digest,
                    timeout=min(10, remaining),
                )
            except (
                OSError,
                ValueError,
                EOFError,
                http.client.HTTPException,
            ) as error:
                failures[name] = str(error)
            else:
                del pending[name]
                failures.pop(name, None)
                print(
                    f"OK {public_url(base, name)}",
                    flush=True,
                )

        if not pending:
            print(
                f"Verified {len(expected)} deployed files.",
                flush=True,
            )
            return

        remaining = deadline - time.monotonic()

        if remaining <= 0:
            break

        print(
            f"Retrying {len(pending)} file(s)...",
            flush=True,
        )
        time.sleep(min(interval, remaining))

    for name in pending:
        reason = failures.get(name, "verification timed out")
        print(
            f"FAILED {public_url(base, name)}: {reason}",
            file=sys.stderr,
        )

    raise SystemExit(1)


if __name__ == "__main__":
    base, archive = sys.argv[1:]
    url = urlsplit(base)

    if (
        url.scheme != "https"
        or not url.netloc
        or url.query
        or url.fragment
    ):
        raise SystemExit(
            f"Invalid Pages deployment URL: {base!r}"
        )

    verify(base, read_artifact(archive))