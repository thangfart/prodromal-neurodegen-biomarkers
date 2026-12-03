from pathlib import Path
import pandas as pd


def load_mci_data(data_dir: str = "../data/processed") -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load the cleaned CTL vs. MCI clinical metadata and gene expression matrices.

    Parameters
    ----------
    data_dir : str, default="../data/processed"
        Relative path from the notebooks directory to the processed data folder.

    Returns
    -------
    tuple[pd.DataFrame, pd.DataFrame]
        (metadata, expression) DataFrames aligned by sample GSM ID.
    """
    base_path = Path(data_dir)
    metadata = pd.read_csv(base_path / "mci_metadata.csv", index_col=0)
    expression = pd.read_csv(base_path / "mci_expression.csv", index_col=0)

    # Ensure strict index alignment
    expression = expression.loc[metadata.index]
    return metadata, expression