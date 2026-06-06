# Temporal Network Analysis and Rich Club Analysis

## Project Overview
This project implements the construction of temporal networks, global rich club analysis, and local rich club analysis based on migration data. Additionally, it performs clustering analysis on the results of local rich club coefficients.

---

## Features
1. **Temporal Network Construction**:
   - Constructs weighted directed networks for each month's migration data.
   - Aggregates all monthly networks into a single network.

2. **Global Rich Club Analysis**:
   - Calculates node strength.
   - Identifies rich nodes based on strength thresholds and computes Temporal Rich Club Coefficients (TRC).

3. **Local Rich Club Analysis**:
   - Computes the ratio of connections between a node and rich nodes to its overall connections.

4. **Clustering Analysis**:
   - Uses Dynamic Time Warping (DTW) to calculate distances between time series of local rich club coefficients.
   - Performs K-Medoids clustering based on DTW distances and evaluates clustering performance using the Silhouette Coefficient.

5. **GeoDetector Analysis**:
   - The code for GeoDetector calculation, the original data, and the calculation results.

---

## Libraries and Versions
The following libraries are used in the code:

- **numpy**: For matrix operations and numerical computations.
- **pandas**: For data loading and processing.
- **networkx**: For graph construction and manipulation.
- **matplotlib**: For data visualization.
- **tqdm**: For progress bar display in loops.
- **tslearn**: For Dynamic Time Warping (DTW) distance calculation.
- **scikit-learn-extra**: For K-Medoids clustering.
- **scikit-learn**: For Silhouette Coefficient calculation.

Recommended library versions:
- `numpy >= 1.21.0`
- `pandas >= 1.3.6`
- `networkx >= 2.6.3`
- `matplotlib >= 3.4.3`
- `tqdm >= 4.62.3`
- `tslearn >= 0.5.2`
- `scikit-learn-extra >= 0.2.0`
- `scikit-learn >= 0.24.2`

---

## File Structure
- **`city_index.csv`**: City index file containing city names and related information.
- **`source data/`**: Directory containing monthly migration data files (`Jan.csv` to `Dec.csv`).
- **`LRC_results.csv`**: Output file containing the results of the local rich club analysis.
- **`code all.ipynb`**: Main code file with all analysis steps.

---

## Outputs
1. **Global Rich Club Analysis**:
   - Plots showing the variation of TRC coefficients with strength thresholds.
   - Outputs a list of rich nodes `rich city.csv`.

2. **Local Rich Club Analysis**:
   - Generates a result file `LRC_results.csv` containing local rich club coefficients for each node.

3. **Clustering Analysis**:
   - Plots showing the Silhouette Coefficient for different numbers of clusters.
   - Time series plots for each cluster.

---