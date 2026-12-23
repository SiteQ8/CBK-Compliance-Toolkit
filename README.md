# <img src="docs/about/mark.svg" width="36" height="36" alt="" align="center"> CBK Compliance Toolkit

<!-- film -->
![Ten seconds of the dashboard: a result of 81%, a number in red that leads to its subdomain, and the list cut down to the two that are not met](docs/about/flow.gif)

An example of how to show management a bank’s result against the 2020 CBK framework.

**[Open it](https://siteq8.github.io/CBK-Compliance-Toolkit/)** | [How it works](https://siteq8.github.io/CBK-Compliance-Toolkit/about/) | [بالعربية](#بالعربية)
<!-- /film -->

The Cybersecurity Framework that the Central Bank of Kuwait issued in 2020 has 36 subdomains in four domains. The dashboard lists them by number, with a green line under what is met and a brown one under what is met in part. What is not met stands on red.

The Cyber and Operational Resilience Framework succeeded it in December 2025, and this repository stays as a reference for the earlier one. For the framework in force use [Sadu](https://sadu.3li.info/), the register that is kept up to date, or the [CORF Workbook](https://siteq8.github.io/CORF/) for a full self-assessment.

## What is in it

| File | What it is |
| --- | --- |
| `docs/index.html` | The dashboard: five figures, the subdomains by number with their state, the maturity of each domain, and the 36 subdomains with a filter by state |
| `docs/cbk_controls.json` | The four domains and their 36 subdomains, as data |
| `app/main.py` | A small server that hands out the page |

The four domains are Governance, Risk Management, and Compliance; Technology and Operations; Third Party Security; and Protection of Electronic Payment Systems. Names and numbers follow version 1.0 of January 2020, which the bank announced in [February 2020](https://www.cbk.gov.kw/en/cbk-news/announcements-and-press-releases/press-releases/2020/02/202002181127-cbk-introduces-cyber-security-framework-for-the-kuwaiti-banking-sector). The text is in [the document on its site](https://www.cbk.gov.kw/en/images/csf-feb-2020-1_v00_tcm10-148304.pdf).

## Demo data

The results on the page are fixed samples that only show how the dashboard reads, and the bank does not exist. The maturity figures are out of 5 for illustration: the framework has a rating table of its own, on page 18 of its guide.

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

It does not run an assessment, check any system or write reports, and it has no database and no sign-in. It stops at the subdomains and does not carry the controls under them: the text the bank issued is the reference. It is not affiliated with or endorsed by the Central Bank of Kuwait.

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="docs/about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Chapter 5 of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), argues for measures that are few and tied to an outcome, the kind a board asks for. This dashboard is an exercise in that. I also keep the list of the 2020 framework here, to check what its successor added.

CBK Compliance Toolkit is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
مثال على عرض نتيجة الالتزام بإطار بنك الكويت المركزي لعام 2020 على الإدارة.

**[افتحها](https://siteq8.github.io/CBK-Compliance-Toolkit/)** | [شرحها](https://siteq8.github.io/CBK-Compliance-Toolkit/about/ar/)
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="docs/about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

سؤال «أين نحن» هو أول ما يحتاج المجلس إلى جوابه، وفي فصل الحوكمة من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) كيف يجيب عنه نموذج النضج ومؤشرات الأداء، وهذه اللوحة تمرين عليه، وفيها أحفظ قائمة إطار 2020 لأرجع إليها حين أقارنه بالذي خلفه.

&rlm;CBK Compliance Toolkit من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## License

MIT. See [LICENSE](LICENSE).
