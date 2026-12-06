# evalvitals-site

The EvalVitals landing page. Live at
**https://xxlya.github.io/evalvitals-site/**

## Layout

    index.html                          the landing page (edit this)
    content/understanding-bottleneck.md the essay in English, as published on X
    content/understanding-bottleneck.zh.md an earlier Chinese draft (not published)
    content/essay-template.html         page shell for the essay
    benchmark/report.html               English benchmark report, copied from
                                        evalwatch-mvp/benchmarks/glassbox/results/
                                        GlassBox_technical_report_EN.html
    assets/                             logo, favicon, EvalRadar console demo
    build.py                            builds everything into docs/
    export_pdf.py                       renders the served page to PDF
    docs/                               generated; GitHub Pages serves from here

`index.html` and `benchmark/report.html` are authored as fragments — no
`<!doctype>`, `<head>` or `<body>`, because they double as Claude Artifacts,
where those are supplied by the renderer. `build.py` fills them in for static
hosting. To refresh the benchmark report, copy the latest English HTML over
`benchmark/report.html` and rebuild.

## Working on it

```bash
python3 build.py            # regenerate docs/
cd docs && python3 -m http.server 8080
```

Then commit and push; Pages redeploys from `docs/` on the default branch.

## PDF

```bash
python3 export_pdf.py http://localhost:8080/ EvalVitals.pdf
```

Needs the local server running. The page reveals sections on scroll, so the
exporter emulates reduced-motion and force-shows every block first — otherwise
the PDF comes out blank.
