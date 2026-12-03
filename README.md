# Articles

Articles and analysis by donghyup on artificial intelligence, software, and technology.

[Read the articles](https://kang-donghyup.github.io/articles/).

## Local Preview

With [Jekyll](https://jekyllrb.com/docs/installation/) installed, run this command from the repository root:

```bash
jekyll serve --host 127.0.0.1 --port 4000 --baseurl "" --future
```

Open <http://127.0.0.1:4000/>. Jekyll rebuilds the site when source files change; refresh the browser to see the result. Restart the server after changing `_config.yml`. The `--future` option includes articles dated later than the local system clock.

## Repository Structure

- `_posts/`: article manuscripts with title, date, and description in their front matter.
- `_layouts/` and `_includes/`: page templates and metadata.
- `assets/site.css`: typography, layout, and responsive styles.
- `editorial/`: writing guidelines, stage prompts, and the research agenda.

## Publication

Pushes to `main` run the [GitHub Pages workflow](.github/workflows/pages.yml). It configures the public URLs, builds the site, validates the generated pages, deploys to GitHub Pages, and verifies the live deployment.

The display name and site description are configured in `_config.yml`. The workflow obtains the public origin and base path from the repository's GitHub Pages settings.
