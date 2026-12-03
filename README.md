# Prodromal Neuro-Transcriptomics: Early Blood-Based Biomarker Discovery

An exploratory bioinformatics and statistical modeling project investigating whether peripheral blood gene expression (mRNA) reveals early, pre-symptomatic biological stress signals in Mild Cognitive Impairment (MCI) prior to overt neurodegeneration.

## Project Overview & Methodology

Rather than relying purely on black-box machine learning, this project combines **causal inference**, **systematic noise baselines**, and **Bayesian probabilistic modeling** to separate true prodromal disease signals from confounding noise (age, sex, and technical batch effects):

1. **Phase 1: Exploratory Data Analysis & Causal Mapping (`01_eda_and_causal_dag.ipynb`)**
   - Acquisition of public blood transcriptomics data from NCBI GEO (Primary cohort: **GSE63060**, AddNeuroMed).
   - Construction of a Directed Acyclic Graph (DAG) using `DoWhy` to explicitly map confounders and batch effects before modeling.
   - Principal Component Analysis (PCA) to inspect technical and demographic clustering.

2. **Phase 2: Noise & Confounder Baselines (`02_noise_baselines.ipynb`)**
   - Establishing quantitative benchmarks that any true biomarker panel must outperform:
     - *Random Gene Baseline:* Classification performance using randomly sampled gene sets.
     - *Demographic Confounder Baseline:* Classification using only clinical metadata (age, sex).
     - *Technical Batch Baseline:* Evaluating whether technical/study variables can be predicted from expression data pre- and post-normalization.

3. **Phase 3: Differential Expression & Biological Pathways (`03_differential_expression_and_pathways.ipynb`)**
   - Confounder-adjusted linear modeling across ~20,000 transcripts (Control vs. MCI) with Benjamini-Hochberg FDR correction.
   - Functional enrichment (`gseapy`) targeting four key prodromal mechanisms: *neuroinflammation*, *mitochondrial dysfunction/oxidative stress*, *proteostasis*, and *RNA splicing dysregulation*.

4. **Phase 4: Bayesian Biomarker Panel (`04_bayesian_biomarker_model.ipynb`)**
   - Bayesian logistic regression (`PyMC` / `Bambi`) on the top candidate gene signature to quantify full posterior uncertainty on small sample sizes ($N \approx 300$) and compare directly against Phase 2 baselines.

## Repository Structure

```text
prodromal-neurodegen-biomarkers/
├── data/
│   ├── raw/                  # Raw GEO files (ignored by Git)
│   └── processed/            # Cleaned expression & metadata tables (ignored by Git)
├── docs/
│   └── project_description.pdf # Full scientific & mathematical project specification
├── notebooks/
│   ├── 01_eda_and_causal_dag.ipynb
│   ├── 02_noise_baselines.ipynb
│   ├── 03_differential_expression_and_pathways.ipynb
│   └── 04_bayesian_biomarker_model.ipynb
├── src/
│   └── utils.py              # Reusable data loading, preprocessing, and plotting helpers
├── environment.yml           # Conda environment specification
└── README.md                 # Project overview & setup guide
```

## Environment Setup

This project uses **Miniconda / Conda** (`conda-forge`) to manage bioinformatics, causal inference, and Bayesian dependencies cleanly.

### Option A: Recreate directly from `environment.yml`
```bash
conda env create -f environment.yml
conda activate neuro-bioinf
```

### Option B: Manual setup from scratch
```bash
# 1. Create environment with core scientific & Bayesian stack
conda create -n neuro-bioinf -c conda-forge python=3.11 pandas numpy scipy scikit-learn statsmodels matplotlib seaborn jupyterlab ipykernel pymc bambi -y

# 2. Activate environment
conda activate neuro-bioinf

# 3. Install bioinformatics & causal inference libraries
pip install GEOparse gseapy dowhy

# 4. Register Jupyter kernel
python -m ipykernel install --user --name=neuro-bioinf --display-name "Python (neuro-bioinf)"
```

## Documentation
For full details on the biological motivation, causal framework, and mathematical methodology, see [`docs/project_description.pdf`](docs/project_description.pdf).