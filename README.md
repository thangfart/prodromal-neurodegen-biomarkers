# Prodromal Neuro-Transcriptomics: Early Blood-Based Biomarker Discovery

A rigorous bioinformatics and statistical modeling project investigating whether peripheral blood gene expression (mRNA) reveals early, pre-symptomatic biological stress signals in Mild Cognitive Impairment (MCI) prior to overt neurodegeneration.

## Key Results & Findings (`GSE63060`, $N = 184$: 80 `MCI`, 104 `CTL`)

Rather than relying purely on black-box machine learning, this project combines **causal inference**, **leak-free noise baselines**, **pathway-anchored differential expression**, and **Bayesian probabilistic modeling** to separate true prodromal disease signals from confounding noise (`age`, `sex`, and BeadChip `batch_slide` effects):

1. **Phase 1: Exploratory Data Analysis & Causal Mapping (`01_eda_and_causal_dag.ipynb`)**
   - Acquired and processed public peripheral blood transcriptomics data from NCBI GEO (**GSE63060**, AddNeuroMed; 21,696 transcripts across 184 participants).
   - Constructed a Directed Acyclic Graph (DAG) using `DoWhy` and performed Principal Component Analysis (PCA), identifying BeadChip slide (`batch_slide`) and patient `age` as primary technical/demographic confounders requiring explicit adjustment.

2. **Phase 2: Noise & Confounder Baselines (`02_noise_baselines.ipynb`)**
   - Established strict, leak-free Stratified 5-Fold Cross-Validation benchmarks:
     - *Demographic Confounder Baseline (`Age + Sex`):* **0.581 Out-of-Fold ROC-AUC** (clinical floor).
     - *Random Gene Baselines:* Quantified chance transcriptomic performance prior to biological feature selection.

3. **Phase 3: Differential Expression & Biological Pathways (`03_differential_expression_and_pathways.ipynb`)**
   - Covariate-adjusted ordinary least squares (OLS) modeling (`~ target_mci + age + sex_male + batch_slide`) across 21,696 transcripts identified **4,241 FDR-significant genes** ($\text{FDR} < 0.05$).
   - Functional enrichment (`gseapy` with KEGG and GO Biological Process) revealed highly coordinated downregulation of two core cellular axes in `MCI` blood: **mitochondrial oxidative phosphorylation (OXPHOS)** and **ribosomal translation machinery**.

4. **Phase 4: Bayesian Biomarker Panel & Permutation Validation (`04_bayesian_biomarker_model.ipynb`)**
   - Constructed a compact, biologically anchored **12-gene panel** spanning mitochondrial bioenergetics (`NDUFA1`, `COX17`, `ATP5F1`, `ATP6V1E1`, `NDUFB6`, `UQCRH`) and ribosomal translation (`RPL36AL`, `RPS25`, `MRPL51`, `MRPL33`, `RPS27A`, `MRPS18C`).
   - Evaluated out-of-sample discrimination using leak-free Stratified 5-Fold CV with strictly in-fold `batch_slide` residualization:
     - **12-Gene Pathway Panel Alone:** **0.799 Out-of-Fold ROC-AUC**
     - **12-Gene Panel + Clinical (`Age + Sex`):** **0.807 Out-of-Fold ROC-AUC**
     - **Size-Matched Null Test (200 Random 12-Gene Panels):** Mean **0.656 ± 0.060 ROC-AUC** (95th percentile = **0.739**; **empirical $p = 0.0050$**).
   - Hamiltonian Monte Carlo sampling (`PyMC`, 4 chains, $\hat{R} = 1.0$) confirmed clean parameter convergence and demonstrated that while co-regulated subunits share multivariable collinearity when modeled jointly, predictive power resides robustly in the combined pathway-level signature.

---

## Summary of Validation Benchmarks

| Model / Feature Set | Validation Strategy | Out-of-Fold ROC-AUC |
| :--- | :--- | :---: |
| Clinical Demographics (`Age + Sex`) | Stratified 5-Fold CV | `0.581` |
| Size-Matched Null (200 Random 12-Gene Panels) | Stratified 5-Fold CV + In-Fold Slide Adj. | `0.656 ± 0.060` |
| **12-Gene Pathway-Anchored Panel** | Stratified 5-Fold CV + In-Fold Slide Adj. | **`0.799`** |
| **12-Gene Panel + Clinical (`Age + Sex`)** | Stratified 5-Fold CV + In-Fold Slide Adj. | **`0.807`** |

---

## Methodological Scope & Next Steps

* **Supported Conclusion:** Peripheral blood expression of mitochondrial respiration and ribosomal translation genes exhibits a statistically robust, batch- and covariate-adjusted association with prodromal Alzheimer's disease (`MCI`) in `GSE63060`.
* **Limitations & Future Work:** Because candidate pathways were prioritized on `GSE63060` prior to cross-validated panel evaluation, external validation on an independent cohort (e.g., `GSE63061`), deconvolution of leukocyte cell-type proportions, and specificity testing against non-AD neurodegenerative controls are necessary before clinical translation.

---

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
└── README.md                 # Project overview, validation benchmarks & setup guide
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