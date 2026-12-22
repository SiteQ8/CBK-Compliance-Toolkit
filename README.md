<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/about/logo-dark.svg">
    <img src="docs/about/logo.svg" height="84" alt="CBK Compliance Toolkit">
  </picture>
</p>
<!-- /logo -->

# CBK Compliance Toolkit

A sample dashboard for the Cybersecurity Framework that the Central Bank of Kuwait issued in 2020. It lists 33 controls in the framework's five domains and shows how a bank's result against them can be put in front of management.

The bank replaced that framework in December 2025 with the Cyber and Operational Resilience Framework. This repository stays as a reference for the earlier one. For the framework in force use [Sadu](https://sadu.3li.info/), the register that is kept up to date, or the [CORF Workbook](https://siteq8.github.io/CORF/) for a full self assessment.

Open it at **https://siteq8.github.io/CBK-Compliance-Toolkit/**

![The dashboard with its sample result](docs/about/shot-en.webp)

## What is in it

| File | What it is |
| --- | --- |
| `docs/index.html` | The dashboard: five figures, a square for each control by domain, the maturity of each domain, and the 33 controls with a filter by state |
| `docs/cbk_controls.json` | The 33 controls with their domains, as data |
| `app/main.py` | A small server that hands out the page |

The five domains are governance, risk management and compliance; technology and operations; third party and cloud risk; incident response and crisis management; and the security of electronic payment systems.

## Demo data

The results on the page are fixed samples that only show how the dashboard reads. The bank does not exist.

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

It does not run an assessment, check any system or write reports, and it has no database and no sign in. The names of the controls are short labels: the text the bank issued is the reference. It is not affiliated with or endorsed by the Central Bank of Kuwait.

<!-- about -->
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="docs/about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

CBK Compliance Toolkit is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). It keeps what the 2020 framework asked for in one list, so the book can say what each later version added and what it left out. It adds:

- What the 2020 framework asked for, before the resilience framework took its place (chapter 4, Laws, Regulations, and Standards)
- An exercise in ranking gaps, with two controls not met and five met in part (chapter 5, Principles of Security Engineering and Risk)
- One page that tells a board where the bank stands (chapter 17, Financial Services Security)

The [About page](https://siteq8.github.io/CBK-Compliance-Toolkit/about/) shows where each of these lands in the book.

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="docs/about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

لوحة تبين كيف تعرض على إدارة البنك نتيجة التزامه بإطار الأمن السيبراني الذي أصدره بنك الكويت المركزي عام 2020، وفيها 33 ضابطا في خمسة مجالات.

أعدها [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

تحفظ الأداة ما طلبه إطار 2020 في قائمة واحدة، فيبين الكتاب ما أضافه كل إصدار بعده وما تركه.

- تمرين على ترتيب الفجوات، وفيه ضابطان غير مطبقين وخمسة مطبقة جزئيا (الفصل 3، إدارة المخاطر)
- ما كان يطلبه إطار 2020 قبل أن يحل محله إطار المرونة (الفصل 4، الحوكمة والسياسات والأطر والامتثال)
- صفحة واحدة تشرح لمجلس الإدارة أين يقف البنك (الفصل 4، الحوكمة والسياسات والأطر والامتثال)

في [صفحة عن الأداة](https://siteq8.github.io/CBK-Compliance-Toolkit/about/ar/) موضع كل إضافة من فصول الكتاب.

<br clear="both">

</div>
<!-- /about -->

## License

MIT. See [LICENSE](LICENSE).
