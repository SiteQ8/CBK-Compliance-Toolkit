# <img src="docs/about/mark.svg" width="36" height="36" alt="" align="center"> CBK Compliance Toolkit

<!-- film -->
![Ten seconds of the dashboard: a result of 84%, a number in red that leads to its subdomain, and the list cut down to the two that are not met](docs/about/flow.gif)

An example of how to show management a bank’s result against the resilience framework of the Central Bank of Kuwait.

**[Open it](https://siteq8.github.io/CBK-Compliance-Toolkit/)** | [How it works](https://siteq8.github.io/CBK-Compliance-Toolkit/about/) | [بالعربية](#بالعربية)
<!-- /film -->

The Cyber and Operational Resilience Framework (CORF), version 1.0 of 3 December 2025, has 93 subdomains in three baselines. The dashboard lists them by number, with a green line under what is met and a brown one under what is met in part. What is not met stands on red, and a dashed line marks what does not apply.

To assess your own institution use [Sadu](https://sadu.3li.info/), or the [CORF Workbook](https://siteq8.github.io/CORF/) with the text of the controls.

## What is in it

| File | What it is |
| --- | --- |
| `docs/index.html` | The dashboard: five figures, the subdomains by number with their state, the compliance and maturity of each domain, and the 93 subdomains with a filter by state |
| `docs/cbk_controls.json` | The three baselines, their domains and subdomains, and the number of controls under each, as data |
| `docs/sample.json` | The results of the sample bank |
| `docs/csf-2020.json` | The four domains and 36 subdomains of the 2020 Cybersecurity Framework, for whoever has old results to compare |
| `build.py` | Works out the figures and writes them into the dashboard |
| `app/main.py` | A small server that hands out the page |

| Baseline | Domains | Subdomains | Controls |
| --- | --- | --- | --- |
| Cyber Resilience Baselines | 6 | 33 | 516 |
| Operational Resilience Baselines | 8 | 17 | 148 |
| Third-Party Risk Management Baselines | 13 | 43 | 211 |
| **Total** | **27** | **93** | **875** |

Names and numbers follow [the document of the Central Bank of Kuwait](https://www.cbk.gov.kw/en/images/corf-170113_v10_tcm10-170113.pdf). Its own summary gives 876 controls while its body lists 875, and the toolkit follows the body. Two of the operational domains, Third-Party Resilience and Cyber Resilience, have no subdomains of their own because the document covers them in the other two baselines.

## How it counts

- A control is in place or it is not, and what does not apply is left out.
- The compliance of a domain is the share of its controls that are in place. The figure for the bank is the average of its domains, so a small domain weighs as much as a large one.
- Maturity has the five levels of the framework: Initial, Ad hoc, Baseline, Advanced and Innovative. A subdomain does not reach the third before all its controls are in place.

Sadu counts the same way.

## Demo data

The results on the page are fixed samples that only show how the dashboard reads, and the bank does not exist. To show other results, change `docs/sample.json` and run `python build.py`, which needs nothing installed.

## Run it

Open `docs/index.html` in a browser, or start the server:

```bash
git clone https://github.com/SiteQ8/CBK-Compliance-Toolkit.git
cd CBK-Compliance-Toolkit
docker compose up -d
```

It listens on port 8000 and answers at `/health`. Without Docker, use Python 3.10 or later:

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Limits

It does not run an assessment, check any system or write reports, and it has no database and no sign-in. It stops at the subdomains and does not carry the text of the controls under them: the document the Central Bank of Kuwait issued is the reference. It is not affiliated with or endorsed by the Central Bank of Kuwait.

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="docs/about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Chapter 5 of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), argues for measures that are few and tied to an outcome, the kind a board asks for. This dashboard is an exercise in that. I also keep the list of the 2020 framework here, to compare it with the one in force.

CBK Compliance Toolkit is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
مثال على عرض نتيجة الالتزام بإطار المرونة السيبرانية والتشغيلية الصادر عن بنك الكويت المركزي على الإدارة.

**[افتحها](https://siteq8.github.io/CBK-Compliance-Toolkit/)** | [شرحها](https://siteq8.github.io/CBK-Compliance-Toolkit/about/ar/)
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="docs/about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

سؤال «أين نحن» هو أول ما يحتاج المجلس إلى جوابه، وفي فصل الحوكمة من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) كيف يجيب عنه نموذج النضج ومؤشرات الأداء، وهذه اللوحة تمرين عليه، وفيها أحفظ قائمة إطار 2020 لأقارنه بالإطار المعمول به اليوم.

&rlm;CBK Compliance Toolkit من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## License

MIT. See [LICENSE](LICENSE).
