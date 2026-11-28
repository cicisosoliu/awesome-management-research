<div align="center">

# Awesome Management Research [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**A curated list of methods, software, scales, data sources and publishing checks for research in management, organisational behaviour, HR, marketing and business analytics.**

Built for doctoral scholars and faculty, with extra attention to researchers in India.

[![links](https://github.com/vijayphd/awesome-management-research/actions/workflows/links.yml/badge.svg)](https://github.com/vijayphd/awesome-management-research/actions/workflows/links.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey.svg)](LICENSE)

</div>

Every paper below links to its DOI, and every DOI was checked against Crossref. Links are checked automatically every week. Items marked *(paid)* need a subscription or licence; everything else is free.

## Contents

- [Research design](#research-design)
- [Measurement and scale development](#measurement-and-scale-development)
- [Validated scales](#validated-scales)
- [Common method bias](#common-method-bias)
- [Structural equation modelling (CB-SEM)](#structural-equation-modelling-cb-sem)
- [PLS-SEM](#pls-sem)
- [Mediation and moderation](#mediation-and-moderation)
- [Statistical power and inference](#statistical-power-and-inference)
- [Qualitative research](#qualitative-research)
- [Systematic reviews](#systematic-reviews)
- [Software](#software)
- [R packages](#r-packages)
- [Python packages](#python-packages)
- [Survey platforms](#survey-platforms)
- [Data sources: India](#data-sources-india)
- [Data sources: global](#data-sources-global)
- [Literature search and reference management](#literature-search-and-reference-management)
- [Choosing a journal and avoiding predatory ones](#choosing-a-journal-and-avoiding-predatory-ones)
- [Reporting standards](#reporting-standards)
- [Open and reproducible research](#open-and-reproducible-research)
- [Free books and courses](#free-books-and-courses)

## Research design

- [Do not cross me: optimizing the use of cross-sectional designs](https://doi.org/10.1007/s10869-018-09613-8) - Spector (2019), *Journal of Business and Psychology*. When a cross-sectional survey is defensible and how to strengthen one.
- [On making causal claims: a review and recommendations](https://doi.org/10.1016/j.leaqua.2010.10.010) - Antonakis, Bendahan, Jacquart & Lalive (2010), *The Leadership Quarterly*. Endogeneity and what it takes to claim cause from observational data.
- [Building theories from case study research](https://doi.org/10.5465/amr.1989.4308385) - Eisenhardt (1989), *Academy of Management Review*. The classic roadmap for theory-building case studies.
- [The Effect](https://theeffectbook.net) - Huntington-Klein. Free online book on research design and causal inference with observational data.
- [Causal Inference: The Mixtape](https://mixtape.scunning.com) - Cunningham. Free online book: matching, regression discontinuity, difference-in-differences, synthetic control.

## Measurement and scale development

- [A brief tutorial on the development of measures for use in survey questionnaires](https://doi.org/10.1177/109442819800100106) - Hinkin (1998), *Organizational Research Methods*. Step-by-step scale development, still the standard reference.
- [Construct measurement and validation procedures in MIS and behavioral research](https://doi.org/10.2307/23044045) - MacKenzie, Podsakoff & Podsakoff (2011), *MIS Quarterly*. A ten-step procedure, including formative versus reflective measurement.
- [Evaluating structural equation models with unobservable variables and measurement error](https://doi.org/10.1177/002224378101800104) - Fornell & Larcker (1981), *Journal of Marketing Research*. Composite reliability, AVE and the Fornell-Larcker criterion.
- [A new criterion for assessing discriminant validity in variance-based SEM](https://doi.org/10.1007/s11747-014-0403-8) - Henseler, Ringle & Sarstedt (2015), *Journal of the Academy of Marketing Science*. The HTMT ratio, now expected by most reviewers.
- [International Personality Item Pool](https://ipip.ori.org) - Public-domain personality items and scales, free to use without permission.
- [APA PsycTests](https://www.apa.org/pubs/databases/psyctests) - Database of tests and measures with permissions information. *(paid)*

## Validated scales

Original sources for widely used workplace scales. Check each scale's terms of use before administering it; some require permission.

| Construct | Source |
|---|---|
| Work engagement (UWES-9) | [Schaufeli, Bakker & Salanova (2006)](https://doi.org/10.1177/0013164405282471), *Educational and Psychological Measurement* |
| Perceived stress (PSS) | [Cohen, Kamarck & Mermelstein (1983)](https://doi.org/10.2307/2136404), *Journal of Health and Social Behavior* |
| Burnout (Copenhagen Burnout Inventory) | [Kristensen, Borritz, Villadsen & Christensen (2005)](https://doi.org/10.1080/02678370500297720), *Work & Stress* |
| Perceived organisational support | [Eisenberger, Huntington, Hutchison & Sowa (1986)](https://doi.org/10.1037/0021-9010.71.3.500), *Journal of Applied Psychology* |
| Affective, continuance and normative commitment | [Allen & Meyer (1990)](https://doi.org/10.1111/j.2044-8325.1990.tb00506.x), *Journal of Occupational Psychology* |
| Job satisfaction (JSS) | [Spector (1985)](https://doi.org/10.1007/BF00929796), *American Journal of Community Psychology* |
| Organisational justice | [Colquitt (2001)](https://doi.org/10.1037/0021-9010.86.3.386), *Journal of Applied Psychology* |
| Psychological safety | [Edmondson (1999)](https://doi.org/10.2307/2666999), *Administrative Science Quarterly* |
| Psychological capital (PCQ) | [Luthans, Avolio, Avey & Norman (2007)](https://doi.org/10.1111/j.1744-6570.2007.00083.x), *Personnel Psychology* |
| Work-family and family-work conflict | [Netemeyer, Boles & McMurrian (1996)](https://doi.org/10.1037/0021-9010.81.4.400), *Journal of Applied Psychology* |
| Helping and voice behaviour | [Van Dyne & LePine (1998)](https://doi.org/10.5465/256902), *Academy of Management Journal* |
| Organisational citizenship and deviance | [Lee & Allen (2002)](https://doi.org/10.1037/0021-9010.87.1.131), *Journal of Applied Psychology* |
| Unethical pro-organisational behaviour | [Umphress, Bingham & Mitchell (2010)](https://doi.org/10.1037/a0019214), *Journal of Applied Psychology* |
| Thriving at work | [Porath, Spreitzer, Gibson & Garnett (2012)](https://doi.org/10.1002/job.756), *Journal of Organizational Behavior* |
| Job crafting | [Tims, Bakker & Derks (2012)](https://doi.org/10.1016/j.jvb.2011.05.009), *Journal of Vocational Behavior* |
| Transformational leadership behaviours | [Podsakoff, MacKenzie, Moorman & Fetter (1990)](https://doi.org/10.1016/1048-9843%2890%2990009-7), *The Leadership Quarterly* |
| Ethical leadership | [Brown, Treviño & Harrison (2005)](https://doi.org/10.1016/j.obhdp.2005.03.002), *Organizational Behavior and Human Decision Processes* |
| Abusive supervision | [Tepper (2000)](https://doi.org/10.5465/1556375), *Academy of Management Journal* |
| General self-efficacy | [Chen, Gully & Eden (2001)](https://doi.org/10.1177/109442810141004), *Organizational Research Methods* |
| Big Five, very brief (TIPI) | [Gosling, Rentfrow & Swann (2003)](https://doi.org/10.1016/S0092-6566%2803%2900046-1), *Journal of Research in Personality* |

## Common method bias

- [Common method biases in behavioral research](https://doi.org/10.1037/0021-9010.88.5.879) - Podsakoff, MacKenzie, Lee & Podsakoff (2003), *Journal of Applied Psychology*. Sources of method bias and procedural and statistical remedies.
- [Sources of method bias in social science research and recommendations on how to control it](https://doi.org/10.1146/annurev-psych-120710-100452) - Podsakoff, MacKenzie & Podsakoff (2012), *Annual Review of Psychology*. The updated review; explains why Harman's single-factor test alone is not enough.
- [Accounting for common method variance in cross-sectional research designs](https://doi.org/10.1037/0021-9010.86.1.114) - Lindell & Whitney (2001), *Journal of Applied Psychology*. The marker-variable technique.
- [Common method bias in PLS-SEM: a full collinearity assessment approach](https://doi.org/10.4018/ijec.2015100101) - Kock (2015), *International Journal of e-Collaboration*. The full-collinearity VIF test used in PLS studies.

## Structural equation modelling (CB-SEM)

- [Structural equation modeling in practice: a review and recommended two-step approach](https://doi.org/10.1037/0033-2909.103.3.411) - Anderson & Gerbing (1988), *Psychological Bulletin*. Test the measurement model before the structural model.
- [Cutoff criteria for fit indexes in covariance structure analysis](https://doi.org/10.1080/10705519909540118) - Hu & Bentler (1999), *Structural Equation Modeling*. The source of the CFI ≥ .95, RMSEA ≤ .06 and SRMR ≤ .08 guidelines.
- [Evaluating goodness-of-fit indexes for testing measurement invariance](https://doi.org/10.1207/S15328007SEM0902_5) - Cheung & Rensvold (2002), *Structural Equation Modeling*. The ΔCFI ≤ .01 rule for invariance testing.
- [Sensitivity of goodness of fit indexes to lack of measurement invariance](https://doi.org/10.1080/10705510701301834) - Chen (2007), *Structural Equation Modeling*. Invariance cut-offs for CFI, RMSEA and SRMR.
- [lavaan tutorial](https://lavaan.ugent.be/tutorial/) - Official walk-through of CFA, SEM, growth models and multigroup analysis in R.
- [sem-in-r](https://github.com/vijayphd/sem-in-r) - Complete reviewer-ready workflow (EFA, CFA, CR/AVE/HTMT, invariance, mediation, moderation, APA write-up) on example data. *(by the maintainer of this list)*

## PLS-SEM

- [Partial Least Squares Structural Equation Modeling (PLS-SEM) Using R](https://doi.org/10.1007/978-3-030-80519-7) - Hair, Hult, Ringle, Sarstedt, Danks & Ray (2021). Open-access textbook using the `seminr` package.
- [When to use and how to report the results of PLS-SEM](https://doi.org/10.1108/EBR-11-2018-0203) - Hair, Risher, Sarstedt & Ringle (2019), *European Business Review*. The reporting checklist most journals follow.
- [Predictive model assessment in PLS-SEM: guidelines for using PLSpredict](https://doi.org/10.1108/EJM-02-2019-0189) - Shmueli, Sarstedt, Hair, Cheah, Ting, Vaithilingam & Ringle (2019), *European Journal of Marketing*. Out-of-sample prediction for PLS models.
- [SmartPLS](https://www.smartpls.com) - Point-and-click PLS-SEM software. *(paid, with a free student version)*

## Mediation and moderation

- [The moderator-mediator variable distinction](https://doi.org/10.1037/0022-3514.51.6.1173) - Baron & Kenny (1986), *Journal of Personality and Social Psychology*. The classic paper; read with the critiques below.
- [Reconsidering Baron and Kenny: myths and truths about mediation analysis](https://doi.org/10.1086/651257) - Zhao, Lynch & Chen (2010), *Journal of Consumer Research*. Why the indirect effect is what matters.
- [Asymptotic and resampling strategies for assessing and comparing indirect effects](https://doi.org/10.3758/BRM.40.3.879) - Preacher & Hayes (2008), *Behavior Research Methods*. Bootstrapped indirect effects and multiple mediators.
- [Improving our understanding of moderation and mediation in strategic management research](https://doi.org/10.1177/1094428115627498) - Aguinis, Edwards & Bradley (2017), *Organizational Research Methods*. Common errors and best practice.
- [PROCESS macro](https://www.processmacro.org) - Hayes's regression-based mediation and moderation tool for SPSS, SAS and R.

## Statistical power and inference

- [A power primer](https://doi.org/10.1037/0033-2909.112.1.155) - Cohen (1992), *Psychological Bulletin*. Effect-size conventions and sample sizes on two pages.
- [G*Power 3](https://doi.org/10.3758/BF03193146) - Faul, Erdfelder, Lang & Buchner (2007), *Behavior Research Methods*. The paper behind the free power-analysis program.
- [The ASA statement on p-values](https://doi.org/10.1080/00031305.2016.1154108) - Wasserstein & Lazar (2016), *The American Statistician*. Six principles for using and reporting p-values.

## Qualitative research

- [Using thematic analysis in psychology](https://doi.org/10.1191/1478088706qp063oa) - Braun & Clarke (2006), *Qualitative Research in Psychology*. The six-phase approach to thematic analysis.
- [Seeking qualitative rigor in inductive research](https://doi.org/10.1177/1094428112452151) - Gioia, Corley & Hamilton (2013), *Organizational Research Methods*. The Gioia method and data structure.
- [Taguette](https://www.taguette.org) - Free, open-source qualitative coding tool that runs in the browser or on your machine.
- [QualCoder](https://github.com/ccbogel/QualCoder) - Free, open-source software for coding text, images, audio and video.
- [NVivo](https://lumivero.com/products/nvivo/) - Widely used qualitative analysis software. *(paid)*
- [ATLAS.ti](https://atlasti.com) - Qualitative analysis software with AI-assisted coding. *(paid)*
- [MAXQDA](https://www.maxqda.com) - Qualitative and mixed-methods analysis software. *(paid)*

## Systematic reviews

- [Towards a methodology for developing evidence-informed management knowledge by means of systematic review](https://doi.org/10.1111/1467-8551.00375) - Tranfield, Denyer & Smart (2003), *British Journal of Management*. Adapting systematic review to management research.
- [The PRISMA 2020 statement](https://doi.org/10.1136/bmj.n71) - Page et al. (2021), *BMJ*. The reporting guideline and flow diagram for systematic reviews.
- [Rayyan](https://www.rayyan.ai) - Screening tool for systematic reviews, with a free tier.
- [bibliometrix](https://www.bibliometrix.org) - R package and Biblioshiny app for bibliometric and science-mapping analysis.
- [VOSviewer](https://www.vosviewer.com) - Free software for building and visualising bibliometric networks.

## Software

- [R](https://www.r-project.org) - The free language and environment for statistics used throughout this list.
- [RStudio Desktop](https://posit.co/products/open-source/rstudio/) - The most widely used free IDE for R.
- [Positron](https://positron.posit.co) - Free next-generation data science IDE for R and Python from Posit.
- [jamovi](https://www.jamovi.org) - Free point-and-click statistics built on R, a friendly alternative to SPSS.
- [JASP](https://jasp-stats.org) - Free point-and-click statistics with frequentist and Bayesian analyses.
- [G*Power](https://www.psychologie.hhu.de/arbeitsgruppen/allgemeine-psychologie-und-arbeitspsychologie/gpower) - Free power analysis for t-tests, F-tests, chi-square and more.
- [Python](https://www.python.org) - General-purpose language with a strong data science ecosystem.
- [SPSS Statistics](https://www.ibm.com/products/spss-statistics) - Point-and-click statistics, still common in Indian universities. *(paid)*
- [Stata](https://www.stata.com) - Statistics software popular in economics and finance. *(paid)*

## R packages

| Task | Packages |
|---|---|
| CFA and SEM | [lavaan](https://cran.r-project.org/package=lavaan), [semTools](https://cran.r-project.org/package=semTools), [semPlot](https://cran.r-project.org/package=semPlot) |
| PLS-SEM | [seminr](https://cran.r-project.org/package=seminr), [cSEM](https://cran.r-project.org/package=cSEM) |
| Reliability and EFA | [psych](https://cran.r-project.org/package=psych), [GPArotation](https://cran.r-project.org/package=GPArotation) |
| Multilevel models | [lme4](https://cran.r-project.org/package=lme4), [performance](https://cran.r-project.org/package=performance) |
| Effects and reporting | [marginaleffects](https://cran.r-project.org/package=marginaleffects), [emmeans](https://cran.r-project.org/package=emmeans), [effectsize](https://cran.r-project.org/package=effectsize), [report](https://cran.r-project.org/package=report) |
| Moderation | [interactions](https://cran.r-project.org/package=interactions) |
| Mediation | [mediation](https://cran.r-project.org/package=mediation), [lavaan](https://cran.r-project.org/package=lavaan) (bootstrapped indirect effects) |
| Meta-analysis | [metafor](https://cran.r-project.org/package=metafor), [meta](https://cran.r-project.org/package=meta) |
| Power analysis | [pwr](https://cran.r-project.org/package=pwr), [simr](https://cran.r-project.org/package=simr) |
| Tables for papers | [modelsummary](https://cran.r-project.org/package=modelsummary), [gtsummary](https://cran.r-project.org/package=gtsummary), [apaTables](https://cran.r-project.org/package=apaTables), [flextable](https://cran.r-project.org/package=flextable) |
| Tidy model output | [broom](https://cran.r-project.org/package=broom) |
| Bibliometrics | [bibliometrix](https://cran.r-project.org/package=bibliometrix) |

## Python packages

- [statsmodels](https://www.statsmodels.org) - Regression, GLMs, ANOVA, time series and statistical tests with R-style formulas.
- [pingouin](https://pingouin-stats.org) - Simple statistical tests with effect sizes, including reliability and mediation.
- [semopy](https://semopy.com) - Structural equation modelling in Python with lavaan-like syntax.
- [factor_analyzer](https://pypi.org/project/factor-analyzer/) - Exploratory and confirmatory factor analysis with rotations.
- [linearmodels](https://pypi.org/project/linearmodels/) - Panel data, instrumental variables and system estimators.
- [lifelines](https://lifelines.readthedocs.io) - Survival analysis: Kaplan-Meier, Cox and parametric models.
- [scikit-learn](https://scikit-learn.org) - Machine learning for prediction-oriented research.

## Survey platforms

- [KoboToolbox](https://www.kobotoolbox.org) - Free, open-source data collection, works offline on phones; good for field surveys.
- [LimeSurvey](https://www.limesurvey.org) - Open-source survey platform you can host yourself, or use the hosted service.
- [Google Forms](https://workspace.google.com/products/forms/) - Free and simple; fine for short surveys, limited for complex logic.
- [Qualtrics](https://www.qualtrics.com) - Full-featured research survey platform; many universities hold licences. *(paid)*

## Data sources: India

- [Open Government Data Platform India](https://data.gov.in) - Datasets published by central and state government bodies.
- [MoSPI microdata catalogue](https://microdata.gov.in) - Unit-level data from national surveys, including the Periodic Labour Force Survey and NSS rounds.
- [RBI Database on Indian Economy](https://data.rbi.org.in) - Banking, monetary, financial market and macroeconomic series.
- [National Family Health Survey](https://www.nfhsiips.in) - Health, nutrition and household data by state and district.
- [Census of India](https://censusindia.gov.in) - Population, housing and economic census tables.
- [CMIE](https://www.cmie.com) - Prowess firm-level financials and the Consumer Pyramids household survey. *(paid)*

## Data sources: global

- [World Bank Open Data](https://data.worldbank.org) - Development indicators for every country.
- [ILOSTAT](https://ilostat.ilo.org) - Labour market statistics: employment, wages, working time, informality.
- [World Values Survey](https://www.worldvaluessurvey.org) - Values and beliefs across about 100 countries over four decades.
- [ICPSR](https://www.icpsr.umich.edu) - Large archive of social science research data.
- [Harvard Dataverse](https://dataverse.harvard.edu) - Open repository of research data, including replication files for published papers.
- [IPUMS](https://www.ipums.org) - Harmonised census and survey microdata from around the world.
- [Our World in Data](https://ourworldindata.org) - Curated, documented global data with charts.
- [Google Dataset Search](https://datasetsearch.research.google.com) - Search engine for datasets across the web.
- [teaching-datasets](https://github.com/vijayphd/teaching-datasets) - Documented synthetic datasets for practising analyses where the true answer is known. *(by the maintainer of this list)*

## Literature search and reference management

- [Google Scholar](https://scholar.google.com) - The broadest academic search engine; use "Cited by" to move forward in time.
- [Semantic Scholar](https://www.semanticscholar.org) - AI-assisted academic search with citation context.
- [OpenAlex](https://openalex.org) - Free, open index of scholarly works, authors and institutions, with an API.
- [Connected Papers](https://www.connectedpapers.com) - Visual graph of papers related to a seed paper.
- [ResearchRabbit](https://www.researchrabbit.ai) - Discovers related papers and authors from a collection.
- [Unpaywall](https://unpaywall.org) - Finds legal open-access copies of paywalled papers.
- [Shodhganga](https://shodhganga.inflibnet.ac.in) - INFLIBNET's repository of Indian doctoral theses; essential for checking what has been done in India.
- [Zotero](https://www.zotero.org) - Free, open-source reference manager with Word and Google Docs plugins.
- [JabRef](https://www.jabref.org) - Free reference manager for BibTeX, good with LaTeX and Quarto.

## Choosing a journal and avoiding predatory ones

- [Journal Indexes](https://journalindexes.com) - Free search of journals by name, ISSN or topic, showing Scopus, Web of Science, ABDC, DOAJ status and predatory flags in one place. *(by the maintainer of
- this list)*
- [JournalCompass](https://journalcompass.com) - Free bilingual search across 43,499 journals with CAS quartile, impact factor, review time and APC, plus an AI journal matcher.
- [Scopus sources](https://www.scopus.com/sources) - Check whether a journal is currently indexed in Scopus.
- [Web of Science Master Journal List](https://mjl.clarivate.com) - Check Web of Science coverage.
- [SCImago Journal & Country Rank](https://www.scimagojr.com) - Free journal quartiles and SJR from Scopus data.
- [ABDC Journal Quality List](https://abdc.edu.au/abdc-journal-quality-list/) - The Australian Business Deans Council ranking, widely used by Indian business schools.
- [UGC-CARE](https://ugccare.unipune.ac.in) - The UGC's Consortium for Academic and Research Ethics site, with guidance on publication quality.
- [DOAJ](https://doaj.org) - Directory of quality open-access journals.
- [Think. Check. Submit.](https://thinkchecksubmit.org) - Checklist for judging whether a journal is trustworthy.
- [Retraction Watch Database](https://retractiondatabase.org) - Search retracted papers before you cite them.
- [COPE](https://publicationethics.org) - Committee on Publication Ethics: guidance on authorship, peer review and misconduct.
- [ORCID](https://orcid.org) - Free persistent researcher ID; many journals now require it.

## Reporting standards

- [APA Journal Article Reporting Standards](https://apastyle.apa.org/jars) - What to report for quantitative, qualitative and mixed-methods studies.
- [EQUATOR Network](https://www.equator-network.org) - Library of reporting guidelines (CONSORT, STROBE, COREQ, PRISMA and many more).
- [PRISMA](https://www.prisma-statement.org) - Reporting guideline and flow diagram for systematic reviews.

## Open and reproducible research

- [Quarto](https://quarto.org) - Write papers, theses and books that run R or Python code; renders to Word, PDF and HTML.
- [OSF](https://osf.io) - Free platform to preregister studies and share data, materials and preprints.
- [AsPredicted](https://aspredicted.org) - Simple one-page preregistration.
- [Zenodo](https://zenodo.org) - Free repository that gives datasets and code a citable DOI.
- [The Turing Way](https://book.the-turing-way.org) - Community handbook on reproducible, ethical and collaborative data science.

## Free books and courses

- [R for Data Science (2e)](https://r4ds.hadley.nz) - Wickham, Çetinkaya-Rundel & Grolemund. The standard introduction to the tidyverse.
- [Forecasting: Principles and Practice (3rd ed.)](https://otexts.com/fpp3/) - Hyndman & Athanasopoulos. Business forecasting in R.
- [An Introduction to Statistical Learning](https://www.statlearning.com) - James, Witten, Hastie & Tibshirani. Machine learning with R and Python editions.
- [Learning Statistics with R](https://learningstatisticswithr.com) - Navarro. A gentle introduction to statistics for social scientists.
- [NPTEL](https://nptel.ac.in) - Free courses from IITs and IISc, including research methodology and business analytics.
- [yuvijen.com](https://yuvijen.com) - Free open textbooks on business analytics, HR analytics, decision science, forecasting and UGC NET preparation. *(by the maintainer of this list)*
- [analytics-labs](https://github.com/vijayphd/analytics-labs) - 26 hands-on labs in Python and R, from descriptive statistics to survival analysis and thesis tables. *(by the maintainer of this list)*

## Contributing

Suggestions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first. In short: one item per pull request, a link to the original source, a one-line description that says why it is useful, and a DOI for every paper.

## License

[![CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)](https://creativecommons.org/licenses/by/4.0/)

This list is licensed under [Creative Commons Attribution 4.0](LICENSE). Maintained by [Dr. Vijayakumar P](https://vijayphd.com).
