> This directory is for development on local WSL(Ubuntu 22.04) system by Zhaoyang Huang.
> 
# Notebook 文件含义

## 1. 前缀含义

1. benchmark_*: 用于进行基准测试的notebook。
2. dev_*: 方法开发过程中用到的notebook。
3. quickstart_*: 单个方法快速执行的notebook。

## 2. 数据

1. 模拟数据
   - cellrank_simulation: cellrank Fig1中的模拟数据。
   - dyntoy_bifuracting_1: dynverse benchmark中的模拟分支数据。
2. 真实数据
   - scvelo_pancreas：scvelo tutorial中胰腺数据。
   - real_silver_fibroblast-reprogramming_treutlein：dynverse benchmark中的成纤维细胞重编程数据。

索引由 [notebook_metadata.csv](notebook_metadata.csv) 生成。类别填写
`quickstart`、`benchmark`、`case` 或 `unkown`；没有额外说明时，
`description` 留空。修改 CSV 后，运行 `python3 scripts/notebook_index.py`
更新下方索引。

<!-- notebook-index:start -->

## Notebook Tables

共 190 个 Git 跟踪的 notebook。两种视图均按 CSV 中的 mod_time 从新到旧排列。

<details>
<summary>按时间 · 最新在前</summary>

| Notebook | 类别 | 说明 | 时间 |
|---|---|---|---|
| [scan&statistic_methods.ipynb](scan%26statistic_methods.ipynb) | unkown |  | 2026-12-07 |
| [downstream_lineage_g2g.ipynb](downstream_lineage_g2g.ipynb) | unkown |  | 2026-12-07 |
| [downstream_lineage_dev.ipynb](downstream_lineage_dev.ipynb) | unkown |  | 2026-12-07 |
| [dev_velovi_pancreas_500_conda.ipynb](dev_velovi_pancreas_500_conda.ipynb) | unkown |  | 2026-12-07 |
| [dev_scvelo_pancreas_dev.ipynb](dev_scvelo_pancreas_dev.ipynb) | unkown |  | 2026-12-07 |
| [dev_scvelo_pancreas_500_conda.ipynb](dev_scvelo_pancreas_500_conda.ipynb) | unkown |  | 2026-12-07 |
| [dev_scvelo_pancreas_500.ipynb](dev_scvelo_pancreas_500.ipynb) | unkown |  | 2026-12-07 |
| [dev_conda.ipynb](dev_conda.ipynb) | unkown |  | 2026-12-07 |
| [data-preview.ipynb](data-preview.ipynb) | unkown |  | 2026-12-07 |
| [benchmark_visualization_pancreas_dynverse_docker.ipynb](benchmark_visualization_pancreas_dynverse_docker.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_visualization_pancreas_beautify.ipynb](benchmark_visualization_pancreas_beautify.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_visualization_pancreas.ipynb](benchmark_visualization_pancreas.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_summary.ipynb](benchmark_summary.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_preprocess.ipynb](benchmark_pancreas_preprocess.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_dynverse_docker.ipynb](benchmark_pancreas_dynverse_docker.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_conda.ipynb](benchmark_pancreas_conda.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_cellrank.ipynb](benchmark_pancreas_cellrank.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_baseline.ipynb](benchmark_pancreas_baseline.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas.ipynb](benchmark_pancreas.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_erythroid_lineage.ipynb](benchmark_erythroid_lineage.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_bonemarrow.ipynb](benchmark_bonemarrow.ipynb) | benchmark |  | 2026-12-07 |
| [26.12.01-velocity_skeleton.ipynb](26.12.01-velocity_skeleton.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.12.01-velocity_metric_wrapper.ipynb](26.12.01-velocity_metric_wrapper.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.12.01-velocity_metric_recovery.ipynb](26.12.01-velocity_metric_recovery.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.12.01-velocity_boundary_ablation.ipynb](26.12.01-velocity_boundary_ablation.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.11.12-pancreas_scvelo_mellon.ipynb](26.11.12-pancreas_scvelo_mellon.ipynb) | unkown |  | 2026-11-12 |
| [26.10.30-tradeseq_plot_trend.ipynb](26.10.30-tradeseq_plot_trend.ipynb) | unkown |  | 2026-10-30 |
| [26.10.27-time_TOME.ipynb](26.10.27-time_TOME.ipynb) | unkown |  | 2026-10-27 |
| [26.10.27-phlower.ipynb](26.10.27-phlower.ipynb) | unkown |  | 2026-10-27 |
| [26.10.26-test.ipynb](26.10.26-test.ipynb) | unkown |  | 2026-10-26 |
| [26.10.19-time_methods.ipynb](26.10.19-time_methods.ipynb) | unkown |  | 2026-10-19 |
| [26.10.14-time_strategy.ipynb](26.10.14-time_strategy.ipynb) | unkown |  | 2026-10-14 |
| [26.10.09-driver_gene_DE.ipynb](26.10.09-driver_gene_DE.ipynb) | unkown |  | 2026-10-09 |
| [26.08.21-velocity_metric_fix.ipynb](26.08.21-velocity_metric_fix.ipynb) | unkown |  | 2026-08-21 |
| [26.08.11-benchmark_pancreas_fix.ipynb](26.08.11-benchmark_pancreas_fix.ipynb) | benchmark |  | 2026-08-11 |
| [26.08.11-benchmark_pancreas_fix copy.ipynb](26.08.11-benchmark_pancreas_fix%20copy.ipynb) | benchmark |  | 2026-08-11 |
| [26.07.23-driver_gene_DE.ipynb](26.07.23-driver_gene_DE.ipynb) | unkown |  | 2026-07-23 |
| [26.07.06-scalability_metric_idea.ipynb](26.07.06-scalability_metric_idea.ipynb) | unkown |  | 2026-07-06 |
| [26.06.17-metacell_extract.ipynb](26.06.17-metacell_extract.ipynb) | unkown |  | 2026-06-17 |
| [26.06.17-metacell_combined.ipynb](26.06.17-metacell_combined.ipynb) | unkown |  | 2026-06-17 |
| [26.06.17-metacell-recovery.ipynb](26.06.17-metacell-recovery.ipynb) | unkown |  | 2026-06-17 |
| [26.06.08-velocity_mst_baseline.ipynb](26.06.08-velocity_mst_baseline.ipynb) | unkown |  | 2026-06-08 |
| [26.06.08-velocity_mst_baseline copy.ipynb](26.06.08-velocity_mst_baseline%20copy.ipynb) | unkown |  | 2026-06-08 |
| [26.06.04-velocity_wrapper_optimization.ipynb](26.06.04-velocity_wrapper_optimization.ipynb) | unkown |  | 2026-06-04 |
| [26.06.03-gastrulation_data_waterfall.ipynb](26.06.03-gastrulation_data_waterfall.ipynb) | unkown |  | 2026-06-03 |
| [26.06.03-gastrulation_data_waterfall copy.ipynb](26.06.03-gastrulation_data_waterfall%20copy.ipynb) | unkown |  | 2026-06-03 |
| [26.06.01-gastrulation_moscot.ipynb](26.06.01-gastrulation_moscot.ipynb) | unkown |  | 2026-06-01 |
| [26.06.01-ery-assembly.ipynb](26.06.01-ery-assembly.ipynb) | unkown |  | 2026-06-01 |
| [26.06.01-ery-assembly copy.ipynb](26.06.01-ery-assembly%20copy.ipynb) | unkown |  | 2026-06-01 |
| [26.05.28-ery-timezone.ipynb](26.05.28-ery-timezone.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-timezone copy.ipynb](26.05.28-ery-timezone%20copy.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-metacell.ipynb](26.05.28-ery-metacell.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-distance_weight.ipynb](26.05.28-ery-distance_weight.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-batch_correction(TODO).ipynb](26.05.28-ery-batch_correction%28TODO%29.ipynb) | unkown |  | 2026-05-28 |
| [26.05.19-ery-moscot.ipynb](26.05.19-ery-moscot.ipynb) | unkown |  | 2026-05-19 |
| [26.05.09-waterflow_analysis.ipynb](26.05.09-waterflow_analysis.ipynb) | unkown |  | 2026-05-09 |
| [26.04.15-cellxgene-cafe_dataset.ipynb](26.04.15-cellxgene-cafe_dataset.ipynb) | unkown |  | 2026-04-15 |
| [26.04.15-cellxgene-cafe.ipynb](26.04.15-cellxgene-cafe.ipynb) | unkown |  | 2026-04-15 |
| [26.04.08-benchmark_pancreas.ipynb](26.04.08-benchmark_pancreas.ipynb) | benchmark |  | 2026-04-08 |
| [26.04.08-benchmark_method_meta.ipynb](26.04.08-benchmark_method_meta.ipynb) | benchmark |  | 2026-04-08 |
| [26.03.20-figure1.D_downstream.ipynb](26.03.20-figure1.D_downstream.ipynb) | unkown |  | 2026-03-20 |
| [26.03.20-case_gastrulation_visualization.ipynb](26.03.20-case_gastrulation_visualization.ipynb) | case |  | 2026-03-20 |
| [26.03.20-case_gastrulation_gene_analysis.ipynb](26.03.20-case_gastrulation_gene_analysis.ipynb) | case |  | 2026-03-20 |
| [26.03.19-case_gastrulation_merge.ipynb](26.03.19-case_gastrulation_merge.ipynb) | case |  | 2026-03-19 |
| [26.03.19-case_gastrulation_local_visualization.ipynb](26.03.19-case_gastrulation_local_visualization.ipynb) | case |  | 2026-03-19 |
| [26.03.18-case_gastrulation_neural.ipynb](26.03.18-case_gastrulation_neural.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_mesoderm.ipynb](26.03.18-case_gastrulation_mesoderm.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_endoderm.ipynb](26.03.18-case_gastrulation_endoderm.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_ectoderm.ipynb](26.03.18-case_gastrulation_ectoderm.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_blood.ipynb](26.03.18-case_gastrulation_blood.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_blast.ipynb](26.03.18-case_gastrulation_blast.ipynb) | case |  | 2026-03-18 |
| [26.03.16-case_gastrulation.ipynb](26.03.16-case_gastrulation.ipynb) | case |  | 2026-03-16 |
| [26.03.13-new_dataset_instruction.ipynb](26.03.13-new_dataset_instruction.ipynb) | unkown |  | 2026-03-13 |
| [26.03.11-quickstart.ipynb](26.03.11-quickstart.ipynb) | quickstart |  | 2026-03-11 |
| [26.03.11-plot_gene_trends.ipynb](26.03.11-plot_gene_trends.ipynb) | unkown |  | 2026-03-11 |
| [26.03.10-generate_notebook_index.ipynb](26.03.10-generate_notebook_index.ipynb) | unkown |  | 2026-03-10 |
| [26.02.09-benchmark_run_bonemarrow.ipynb](26.02.09-benchmark_run_bonemarrow.ipynb) | benchmark |  | 2026-02-09 |
| [26.02.05-quickstart_pancreas_veloae.ipynb](26.02.05-quickstart_pancreas_veloae.ipynb) | quickstart |  | 2026-02-05 |
| [26.02.05-benchmark_pancreas.ipynb](26.02.05-benchmark_pancreas.ipynb) | benchmark |  | 2026-02-05 |
| [26.02.02-subset_trajectory.ipynb](26.02.02-subset_trajectory.ipynb) | unkown |  | 2026-02-02 |
| [26.02.02-gastrulation_case_data.ipynb](26.02.02-gastrulation_case_data.ipynb) | case |  | 2026-02-02 |
| [26.02.02-gastrulation_case.ipynb](26.02.02-gastrulation_case.ipynb) | case |  | 2026-02-02 |
| [26.01.30-milestone_figure.ipynb](26.01.30-milestone_figure.ipynb) | unkown |  | 2026-01-30 |
| [26.01.29-subset_trajectory.ipynb](26.01.29-subset_trajectory.ipynb) | unkown |  | 2026-01-29 |
| [26.01.28-metric_feature_simulation.ipynb](26.01.28-metric_feature_simulation.ipynb) | unkown |  | 2026-01-28 |
| [26.01.28-metric_feature.ipynb](26.01.28-metric_feature.ipynb) | unkown |  | 2026-01-28 |
| [26.01.28-metric_cluster.ipynb](26.01.28-metric_cluster.ipynb) | unkown |  | 2026-01-28 |
| [26.01.20-metric_embedding.ipynb](26.01.20-metric_embedding.ipynb) | unkown |  | 2026-01-20 |
| [25.12.31-figure1.C_viusalization.ipynb](25.12.31-figure1.C_viusalization.ipynb) | unkown |  | 2025-12-31 |
| [25.12.24-benchmark_summary.ipynb](25.12.24-benchmark_summary.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_run_pancreas.ipynb](25.12.24-benchmark_run_pancreas.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_run_erythroid_lineage.ipynb](25.12.24-benchmark_run_erythroid_lineage.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_run_bone_marrow.ipynb](25.12.24-benchmark_run_bone_marrow.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_pancreas_test.ipynb](25.12.24-benchmark_pancreas_test.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_merge.ipynb](25.12.24-benchmark_merge.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.23-conda_env_export.ipynb](25.12.23-conda_env_export.ipynb) | unkown |  | 2025-12-23 |
| [25.12.19-scan_method_to_get_prior_information.ipynb](25.12.19-scan_method_to_get_prior_information.ipynb) | unkown |  | 2025-12-19 |
| [25.12.19-plot_pie.ipynb](25.12.19-plot_pie.ipynb) | unkown |  | 2025-12-19 |
| [25.12.19-method_metadata.ipynb](25.12.19-method_metadata.ipynb) | unkown |  | 2025-12-19 |
| [25.12.17-cellxgene_scvelo_pancreas.ipynb](25.12.17-cellxgene_scvelo_pancreas.ipynb) | unkown |  | 2025-12-17 |
| [25.12.15-atlas_time_series_story.ipynb](25.12.15-atlas_time_series_story.ipynb) | unkown |  | 2025-12-15 |
| [25.12.12-atlas_time_wrapper_test.ipynb](25.12.12-atlas_time_wrapper_test.ipynb) | unkown |  | 2025-12-12 |
| [25.12.08-atlas_stavia.ipynb](25.12.08-atlas_stavia.ipynb) | unkown |  | 2025-12-08 |
| [25.12.08-atlas.ipynb](25.12.08-atlas.ipynb) | unkown |  | 2025-12-08 |
| [25.12.03-lineage_showcase.ipynb](25.12.03-lineage_showcase.ipynb) | case |  | 2025-12-03 |
| [25.12.02-test_colab_env.ipynb](25.12.02-test_colab_env.ipynb) | unkown |  | 2025-12-02 |
| [25.12.02-plot_stream.ipynb](25.12.02-plot_stream.ipynb) | unkown |  | 2025-12-02 |
| [25.11.26-plot_trajectory_optimization.ipynb](25.11.26-plot_trajectory_optimization.ipynb) | unkown |  | 2025-11-26 |
| [25.11.26-multiscale_simplify.ipynb](25.11.26-multiscale_simplify.ipynb) | unkown |  | 2025-11-26 |
| [25.11.19-plot_overview.ipynb](25.11.19-plot_overview.ipynb) | unkown |  | 2025-11-19 |
| [25.11.18-problem_cellrank_sovle.ipynb](25.11.18-problem_cellrank_sovle.ipynb) | unkown |  | 2025-11-18 |
| [25.11.18-problem_cellrank_run.ipynb](25.11.18-problem_cellrank_run.ipynb) | unkown |  | 2025-11-18 |
| [25.11.07-add_trajectory_h5ad_scvelo.ipynb](25.11.07-add_trajectory_h5ad_scvelo.ipynb) | unkown |  | 2025-11-07 |
| [25.11.06-pancreas_information.ipynb](25.11.06-pancreas_information.ipynb) | unkown |  | 2025-11-06 |
| [25.11.05-problem_dynamo_visualization_solve.ipynb](25.11.05-problem_dynamo_visualization_solve.ipynb) | unkown |  | 2025-11-05 |
| [25.11.05-problem_dynamo_visualization.ipynb](25.11.05-problem_dynamo_visualization.ipynb) | unkown |  | 2025-11-05 |
| [25.10.31-visualization_speed_up.ipynb](25.10.31-visualization_speed_up.ipynb) | unkown |  | 2025-10-31 |
| [25.10.31-benchmark_save_for_single_file.ipynb](25.10.31-benchmark_save_for_single_file.ipynb) | benchmark |  | 2025-10-31 |
| [25.10.29-problem_stavia_visualization_pancreas_cellrank.ipynb](25.10.29-problem_stavia_visualization_pancreas_cellrank.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_stavia_visualization.ipynb](25.10.29-problem_stavia_visualization.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_pyrovelocity_run.ipynb](25.10.29-problem_pyrovelocity_run.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_celldancer_visualization_solve.ipynb](25.10.29-problem_celldancer_visualization_solve.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_celldancer_visualization.ipynb](25.10.29-problem_celldancer_visualization.ipynb) | unkown |  | 2025-10-29 |
| [25.10.28-benchmark_visualization_500.ipynb](25.10.28-benchmark_visualization_500.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_visualization.ipynb](25.10.28-benchmark_visualization.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_run_conda_500.ipynb](25.10.28-benchmark_run_conda_500.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_run.ipynb](25.10.28-benchmark_run.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_dynverse_docker_500.ipynb](25.10.28-benchmark_dynverse_docker_500.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.27-metric_fix.ipynb](25.10.27-metric_fix.ipynb) | unkown |  | 2025-10-27 |
| [25.10.27-data_preview.ipynb](25.10.27-data_preview.ipynb) | unkown |  | 2025-10-27 |
| [25.10.24-conda_env_run.ipynb](25.10.24-conda_env_run.ipynb) | unkown |  | 2025-10-24 |
| [25.10.23-methods_run_docker.ipynb](25.10.23-methods_run_docker.ipynb) | unkown |  | 2025-10-23 |
| [25.10.23-docker_gpu_test.ipynb](25.10.23-docker_gpu_test.ipynb) | unkown |  | 2025-10-23 |
| [25.10.20-stavia_docker.ipynb](25.10.20-stavia_docker.ipynb) | unkown |  | 2025-10-20 |
| [25.10.20-stavia_conda.ipynb](25.10.20-stavia_conda.ipynb) | unkown |  | 2025-10-20 |
| [25.10.17-trajectory_visualization.ipynb](25.10.17-trajectory_visualization.ipynb) | unkown |  | 2025-10-17 |
| [25.10.17-trajectory_history_write&read.ipynb](25.10.17-trajectory_history_write%26read.ipynb) | unkown |  | 2025-10-17 |
| [25.10.15-unitvelo.ipynb](25.10.15-unitvelo.ipynb) | unkown |  | 2025-10-15 |
| [25.10.14-celldancer_velocity_wrapper_projection.ipynb](25.10.14-celldancer_velocity_wrapper_projection.ipynb) | unkown |  | 2025-10-14 |
| [25.10.14-celldancer.ipynb](25.10.14-celldancer.ipynb) | unkown |  | 2025-10-14 |
| [25.10.13-pyrovelocity.ipynb](25.10.13-pyrovelocity.ipynb) | unkown |  | 2025-10-13 |
| [25.09.26-scan&statistic_methods.ipynb](25.09.26-scan%26statistic_methods.ipynb) | unkown |  | 2025-09-26 |
| [25.09.26-dynamo.ipynb](25.09.26-dynamo.ipynb) | unkown |  | 2025-09-26 |
| [25.09.24-velocity_wrapper_optimized.ipynb](25.09.24-velocity_wrapper_optimized.ipynb) | unkown |  | 2025-09-24 |
| [25.09.24-veloae.ipynb](25.09.24-veloae.ipynb) | unkown |  | 2025-09-24 |
| [25.09.18-velocity_compairson.ipynb](25.09.18-velocity_compairson.ipynb) | unkown |  | 2025-09-18 |
| [25.09.17-pseudo_velocity&metric.ipynb](25.09.17-pseudo_velocity%26metric.ipynb) | unkown |  | 2025-09-17 |
| [25.09.16-scan_method.ipynb](25.09.16-scan_method.ipynb) | unkown |  | 2025-09-16 |
| [25.09.16-benchmark_linear_wrapper.ipynb](25.09.16-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-16 |
| [25.09.15-docker_optimize.ipynb](25.09.15-docker_optimize.ipynb) | unkown |  | 2025-09-15 |
| [25.09.11-recognize_prior_infomation.ipynb](25.09.11-recognize_prior_infomation.ipynb) | unkown |  | 2025-09-11 |
| [25.09.09-benchmark_linear_wrapper.ipynb](25.09.09-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-09 |
| [25.09.08-benchmark_linear_wrapper.ipynb](25.09.08-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-08 |
| [25.09.05-benchmark_linear_wrapper.ipynb](25.09.05-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-05 |
| [25.09.04-pseudotime_correlation.ipynb](25.09.04-pseudotime_correlation.ipynb) | unkown |  | 2025-09-04 |
| [25.09.01-benchmark.ipynb](25.09.01-benchmark.ipynb) | benchmark |  | 2025-09-01 |
| [25.07.24-raytune_scvelo.ipynb](25.07.24-raytune_scvelo.ipynb) | unkown |  | 2025-07-24 |
| [25.07.24-raytune_paga.ipynb](25.07.24-raytune_paga.ipynb) | unkown |  | 2025-07-24 |
| [25.07.24-quickstart.ipynb](25.07.24-quickstart.ipynb) | quickstart |  | 2025-07-24 |
| [25.07.24-benchmark.ipynb](25.07.24-benchmark.ipynb) | benchmark |  | 2025-07-24 |
| [25.07.21-quickstart_optimized.ipynb](25.07.21-quickstart_optimized.ipynb) | quickstart |  | 2025-07-21 |
| [25.07.21-benchmark_optimized copy.ipynb](25.07.21-benchmark_optimized%20copy.ipynb) | benchmark |  | 2025-07-21 |
| [25.07.21-benchmark_optimized copy 2.ipynb](25.07.21-benchmark_optimized%20copy%202.ipynb) | benchmark |  | 2025-07-21 |
| [25.07.20-dev_palantir_bonemarrow.ipynb](25.07.20-dev_palantir_bonemarrow.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_erythroid_lineage_500_bak.ipynb](25.07.20-dev_erythroid_lineage_500_bak.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_erythroid_lineage_500.ipynb](25.07.20-dev_erythroid_lineage_500.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_cellrank_simulation.ipynb](25.07.20-dev_cellrank_simulation.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_cellrank_simulation-palantir.ipynb](25.07.20-dev_cellrank_simulation-palantir.ipynb) | unkown | palantir | 2025-07-20 |
| [25.07.20-dev_cellrank_simulation-cellrank.ipynb](25.07.20-dev_cellrank_simulation-cellrank.ipynb) | unkown | cellrank | 2025-07-20 |
| [25.07.20-dev_cellrank_pancrease_500.ipynb](25.07.20-dev_cellrank_pancrease_500.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_cellrank_bonemarrow_500.ipynb](25.07.20-dev_cellrank_bonemarrow_500.ipynb) | unkown |  | 2025-07-20 |
| [25.07.19-cellxgene_scvelo_pancreas.ipynb](25.07.19-cellxgene_scvelo_pancreas.ipynb) | unkown |  | 2025-07-19 |
| [25.07.19-cellxgene_cellrank_simulation_new_cxgxf.ipynb](25.07.19-cellxgene_cellrank_simulation_new_cxgxf.ipynb) | unkown |  | 2025-07-19 |
| [25.07.19-cellxgene_cellrank_simulation_new.ipynb](25.07.19-cellxgene_cellrank_simulation_new.ipynb) | unkown |  | 2025-07-19 |
| [25.07.19-cellxgene_cellrank_simulation.ipynb](25.07.19-cellxgene_cellrank_simulation.ipynb) | unkown |  | 2025-07-19 |
| [25.07.18-benchmark_scvelo_pancreas_500.ipynb](25.07.18-benchmark_scvelo_pancreas_500.ipynb) | benchmark |  | 2025-07-18 |
| [25.07.18-benchmark_scvelo_pancreas.ipynb](25.07.18-benchmark_scvelo_pancreas.ipynb) | benchmark |  | 2025-07-18 |
| [25.07.18-benchmark_real_silver_fibroblast-reprogramming_treutlein.ipynb](25.07.18-benchmark_real_silver_fibroblast-reprogramming_treutlein.ipynb) | benchmark | reprogramming treutlein | 2025-07-18 |
| [25.07.18-benchmark_dyntoy_bifurcating_1.ipynb](25.07.18-benchmark_dyntoy_bifurcating_1.ipynb) | benchmark |  | 2025-07-18 |
| [25.07.18-benchmark_cellrank_simulation.ipynb](25.07.18-benchmark_cellrank_simulation.ipynb) | benchmark |  | 2025-07-18 |
| [25.07.17-quickstart_linear_Comp1_python_function.ipynb](25.07.17-quickstart_linear_Comp1_python_function.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_linear_Comp1_dynverse_docker.ipynb](25.07.17-quickstart_linear_Comp1_dynverse_docker.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_Slingshot_dynverse_docker.ipynb](25.07.17-quickstart_direct_Slingshot_dynverse_docker.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_PAGA_python_function.ipynb](25.07.17-quickstart_direct_PAGA_python_function.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_PAGA_dynverse_docker.ipynb](25.07.17-quickstart_direct_PAGA_dynverse_docker.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_PAGA_cfe_docker.ipynb](25.07.17-quickstart_direct_PAGA_cfe_docker.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.16-test_write_h5ad.ipynb](25.07.16-test_write_h5ad.ipynb) | unkown |  | 2025-07-16 |
| [25.07.16-test_write.ipynb](25.07.16-test_write.ipynb) | unkown |  | 2025-07-16 |
| [25.07.16-test_read.ipynb](25.07.16-test_read.ipynb) | unkown |  | 2025-07-16 |
| [25.07.16-test_plot.ipynb](25.07.16-test_plot.ipynb) | unkown |  | 2025-07-16 |

</details>

<details>
<summary>按类别 · 类内最新在前</summary>

### quickstart（10）

| Notebook | 类别 | 说明 | 时间 |
|---|---|---|---|
| [26.03.11-quickstart.ipynb](26.03.11-quickstart.ipynb) | quickstart |  | 2026-03-11 |
| [26.02.05-quickstart_pancreas_veloae.ipynb](26.02.05-quickstart_pancreas_veloae.ipynb) | quickstart |  | 2026-02-05 |
| [25.07.24-quickstart.ipynb](25.07.24-quickstart.ipynb) | quickstart |  | 2025-07-24 |
| [25.07.21-quickstart_optimized.ipynb](25.07.21-quickstart_optimized.ipynb) | quickstart |  | 2025-07-21 |
| [25.07.17-quickstart_linear_Comp1_python_function.ipynb](25.07.17-quickstart_linear_Comp1_python_function.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_linear_Comp1_dynverse_docker.ipynb](25.07.17-quickstart_linear_Comp1_dynverse_docker.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_Slingshot_dynverse_docker.ipynb](25.07.17-quickstart_direct_Slingshot_dynverse_docker.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_PAGA_python_function.ipynb](25.07.17-quickstart_direct_PAGA_python_function.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_PAGA_dynverse_docker.ipynb](25.07.17-quickstart_direct_PAGA_dynverse_docker.ipynb) | quickstart |  | 2025-07-17 |
| [25.07.17-quickstart_direct_PAGA_cfe_docker.ipynb](25.07.17-quickstart_direct_PAGA_cfe_docker.ipynb) | quickstart |  | 2025-07-17 |

### benchmark（43）

| Notebook | 类别 | 说明 | 时间 |
|---|---|---|---|
| [benchmark_visualization_pancreas_dynverse_docker.ipynb](benchmark_visualization_pancreas_dynverse_docker.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_visualization_pancreas_beautify.ipynb](benchmark_visualization_pancreas_beautify.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_visualization_pancreas.ipynb](benchmark_visualization_pancreas.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_summary.ipynb](benchmark_summary.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_preprocess.ipynb](benchmark_pancreas_preprocess.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_dynverse_docker.ipynb](benchmark_pancreas_dynverse_docker.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_conda.ipynb](benchmark_pancreas_conda.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_cellrank.ipynb](benchmark_pancreas_cellrank.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas_baseline.ipynb](benchmark_pancreas_baseline.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_pancreas.ipynb](benchmark_pancreas.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_erythroid_lineage.ipynb](benchmark_erythroid_lineage.ipynb) | benchmark |  | 2026-12-07 |
| [benchmark_bonemarrow.ipynb](benchmark_bonemarrow.ipynb) | benchmark |  | 2026-12-07 |
| [26.08.11-benchmark_pancreas_fix.ipynb](26.08.11-benchmark_pancreas_fix.ipynb) | benchmark |  | 2026-08-11 |
| [26.08.11-benchmark_pancreas_fix copy.ipynb](26.08.11-benchmark_pancreas_fix%20copy.ipynb) | benchmark |  | 2026-08-11 |
| [26.04.08-benchmark_pancreas.ipynb](26.04.08-benchmark_pancreas.ipynb) | benchmark |  | 2026-04-08 |
| [26.04.08-benchmark_method_meta.ipynb](26.04.08-benchmark_method_meta.ipynb) | benchmark |  | 2026-04-08 |
| [26.02.09-benchmark_run_bonemarrow.ipynb](26.02.09-benchmark_run_bonemarrow.ipynb) | benchmark |  | 2026-02-09 |
| [26.02.05-benchmark_pancreas.ipynb](26.02.05-benchmark_pancreas.ipynb) | benchmark |  | 2026-02-05 |
| [25.12.24-benchmark_summary.ipynb](25.12.24-benchmark_summary.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_run_pancreas.ipynb](25.12.24-benchmark_run_pancreas.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_run_erythroid_lineage.ipynb](25.12.24-benchmark_run_erythroid_lineage.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_run_bone_marrow.ipynb](25.12.24-benchmark_run_bone_marrow.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_pancreas_test.ipynb](25.12.24-benchmark_pancreas_test.ipynb) | benchmark |  | 2025-12-24 |
| [25.12.24-benchmark_merge.ipynb](25.12.24-benchmark_merge.ipynb) | benchmark |  | 2025-12-24 |
| [25.10.31-benchmark_save_for_single_file.ipynb](25.10.31-benchmark_save_for_single_file.ipynb) | benchmark |  | 2025-10-31 |
| [25.10.28-benchmark_visualization_500.ipynb](25.10.28-benchmark_visualization_500.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_visualization.ipynb](25.10.28-benchmark_visualization.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_run_conda_500.ipynb](25.10.28-benchmark_run_conda_500.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_run.ipynb](25.10.28-benchmark_run.ipynb) | benchmark |  | 2025-10-28 |
| [25.10.28-benchmark_dynverse_docker_500.ipynb](25.10.28-benchmark_dynverse_docker_500.ipynb) | benchmark |  | 2025-10-28 |
| [25.09.16-benchmark_linear_wrapper.ipynb](25.09.16-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-16 |
| [25.09.09-benchmark_linear_wrapper.ipynb](25.09.09-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-09 |
| [25.09.08-benchmark_linear_wrapper.ipynb](25.09.08-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-08 |
| [25.09.05-benchmark_linear_wrapper.ipynb](25.09.05-benchmark_linear_wrapper.ipynb) | benchmark |  | 2025-09-05 |
| [25.09.01-benchmark.ipynb](25.09.01-benchmark.ipynb) | benchmark |  | 2025-09-01 |
| [25.07.24-benchmark.ipynb](25.07.24-benchmark.ipynb) | benchmark |  | 2025-07-24 |
| [25.07.21-benchmark_optimized copy.ipynb](25.07.21-benchmark_optimized%20copy.ipynb) | benchmark |  | 2025-07-21 |
| [25.07.21-benchmark_optimized copy 2.ipynb](25.07.21-benchmark_optimized%20copy%202.ipynb) | benchmark |  | 2025-07-21 |
| [25.07.18-benchmark_scvelo_pancreas_500.ipynb](25.07.18-benchmark_scvelo_pancreas_500.ipynb) | benchmark |  | 2025-07-18 |
| [25.07.18-benchmark_scvelo_pancreas.ipynb](25.07.18-benchmark_scvelo_pancreas.ipynb) | benchmark |  | 2025-07-18 |
| [25.07.18-benchmark_real_silver_fibroblast-reprogramming_treutlein.ipynb](25.07.18-benchmark_real_silver_fibroblast-reprogramming_treutlein.ipynb) | benchmark | reprogramming treutlein | 2025-07-18 |
| [25.07.18-benchmark_dyntoy_bifurcating_1.ipynb](25.07.18-benchmark_dyntoy_bifurcating_1.ipynb) | benchmark |  | 2025-07-18 |
| [25.07.18-benchmark_cellrank_simulation.ipynb](25.07.18-benchmark_cellrank_simulation.ipynb) | benchmark |  | 2025-07-18 |

### case（14）

| Notebook | 类别 | 说明 | 时间 |
|---|---|---|---|
| [26.03.20-case_gastrulation_visualization.ipynb](26.03.20-case_gastrulation_visualization.ipynb) | case |  | 2026-03-20 |
| [26.03.20-case_gastrulation_gene_analysis.ipynb](26.03.20-case_gastrulation_gene_analysis.ipynb) | case |  | 2026-03-20 |
| [26.03.19-case_gastrulation_merge.ipynb](26.03.19-case_gastrulation_merge.ipynb) | case |  | 2026-03-19 |
| [26.03.19-case_gastrulation_local_visualization.ipynb](26.03.19-case_gastrulation_local_visualization.ipynb) | case |  | 2026-03-19 |
| [26.03.18-case_gastrulation_neural.ipynb](26.03.18-case_gastrulation_neural.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_mesoderm.ipynb](26.03.18-case_gastrulation_mesoderm.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_endoderm.ipynb](26.03.18-case_gastrulation_endoderm.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_ectoderm.ipynb](26.03.18-case_gastrulation_ectoderm.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_blood.ipynb](26.03.18-case_gastrulation_blood.ipynb) | case |  | 2026-03-18 |
| [26.03.18-case_gastrulation_blast.ipynb](26.03.18-case_gastrulation_blast.ipynb) | case |  | 2026-03-18 |
| [26.03.16-case_gastrulation.ipynb](26.03.16-case_gastrulation.ipynb) | case |  | 2026-03-16 |
| [26.02.02-gastrulation_case_data.ipynb](26.02.02-gastrulation_case_data.ipynb) | case |  | 2026-02-02 |
| [26.02.02-gastrulation_case.ipynb](26.02.02-gastrulation_case.ipynb) | case |  | 2026-02-02 |
| [25.12.03-lineage_showcase.ipynb](25.12.03-lineage_showcase.ipynb) | case |  | 2025-12-03 |

### unkown（123）

| Notebook | 类别 | 说明 | 时间 |
|---|---|---|---|
| [scan&statistic_methods.ipynb](scan%26statistic_methods.ipynb) | unkown |  | 2026-12-07 |
| [downstream_lineage_g2g.ipynb](downstream_lineage_g2g.ipynb) | unkown |  | 2026-12-07 |
| [downstream_lineage_dev.ipynb](downstream_lineage_dev.ipynb) | unkown |  | 2026-12-07 |
| [dev_velovi_pancreas_500_conda.ipynb](dev_velovi_pancreas_500_conda.ipynb) | unkown |  | 2026-12-07 |
| [dev_scvelo_pancreas_dev.ipynb](dev_scvelo_pancreas_dev.ipynb) | unkown |  | 2026-12-07 |
| [dev_scvelo_pancreas_500_conda.ipynb](dev_scvelo_pancreas_500_conda.ipynb) | unkown |  | 2026-12-07 |
| [dev_scvelo_pancreas_500.ipynb](dev_scvelo_pancreas_500.ipynb) | unkown |  | 2026-12-07 |
| [dev_conda.ipynb](dev_conda.ipynb) | unkown |  | 2026-12-07 |
| [data-preview.ipynb](data-preview.ipynb) | unkown |  | 2026-12-07 |
| [26.12.01-velocity_skeleton.ipynb](26.12.01-velocity_skeleton.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.12.01-velocity_metric_wrapper.ipynb](26.12.01-velocity_metric_wrapper.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.12.01-velocity_metric_recovery.ipynb](26.12.01-velocity_metric_recovery.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.12.01-velocity_boundary_ablation.ipynb](26.12.01-velocity_boundary_ablation.ipynb) | unkown | Velocity指标测试ChatGPT | 2026-12-01 |
| [26.11.12-pancreas_scvelo_mellon.ipynb](26.11.12-pancreas_scvelo_mellon.ipynb) | unkown |  | 2026-11-12 |
| [26.10.30-tradeseq_plot_trend.ipynb](26.10.30-tradeseq_plot_trend.ipynb) | unkown |  | 2026-10-30 |
| [26.10.27-time_TOME.ipynb](26.10.27-time_TOME.ipynb) | unkown |  | 2026-10-27 |
| [26.10.27-phlower.ipynb](26.10.27-phlower.ipynb) | unkown |  | 2026-10-27 |
| [26.10.26-test.ipynb](26.10.26-test.ipynb) | unkown |  | 2026-10-26 |
| [26.10.19-time_methods.ipynb](26.10.19-time_methods.ipynb) | unkown |  | 2026-10-19 |
| [26.10.14-time_strategy.ipynb](26.10.14-time_strategy.ipynb) | unkown |  | 2026-10-14 |
| [26.10.09-driver_gene_DE.ipynb](26.10.09-driver_gene_DE.ipynb) | unkown |  | 2026-10-09 |
| [26.08.21-velocity_metric_fix.ipynb](26.08.21-velocity_metric_fix.ipynb) | unkown |  | 2026-08-21 |
| [26.07.23-driver_gene_DE.ipynb](26.07.23-driver_gene_DE.ipynb) | unkown |  | 2026-07-23 |
| [26.07.06-scalability_metric_idea.ipynb](26.07.06-scalability_metric_idea.ipynb) | unkown |  | 2026-07-06 |
| [26.06.17-metacell_extract.ipynb](26.06.17-metacell_extract.ipynb) | unkown |  | 2026-06-17 |
| [26.06.17-metacell_combined.ipynb](26.06.17-metacell_combined.ipynb) | unkown |  | 2026-06-17 |
| [26.06.17-metacell-recovery.ipynb](26.06.17-metacell-recovery.ipynb) | unkown |  | 2026-06-17 |
| [26.06.08-velocity_mst_baseline.ipynb](26.06.08-velocity_mst_baseline.ipynb) | unkown |  | 2026-06-08 |
| [26.06.08-velocity_mst_baseline copy.ipynb](26.06.08-velocity_mst_baseline%20copy.ipynb) | unkown |  | 2026-06-08 |
| [26.06.04-velocity_wrapper_optimization.ipynb](26.06.04-velocity_wrapper_optimization.ipynb) | unkown |  | 2026-06-04 |
| [26.06.03-gastrulation_data_waterfall.ipynb](26.06.03-gastrulation_data_waterfall.ipynb) | unkown |  | 2026-06-03 |
| [26.06.03-gastrulation_data_waterfall copy.ipynb](26.06.03-gastrulation_data_waterfall%20copy.ipynb) | unkown |  | 2026-06-03 |
| [26.06.01-gastrulation_moscot.ipynb](26.06.01-gastrulation_moscot.ipynb) | unkown |  | 2026-06-01 |
| [26.06.01-ery-assembly.ipynb](26.06.01-ery-assembly.ipynb) | unkown |  | 2026-06-01 |
| [26.06.01-ery-assembly copy.ipynb](26.06.01-ery-assembly%20copy.ipynb) | unkown |  | 2026-06-01 |
| [26.05.28-ery-timezone.ipynb](26.05.28-ery-timezone.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-timezone copy.ipynb](26.05.28-ery-timezone%20copy.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-metacell.ipynb](26.05.28-ery-metacell.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-distance_weight.ipynb](26.05.28-ery-distance_weight.ipynb) | unkown |  | 2026-05-28 |
| [26.05.28-ery-batch_correction(TODO).ipynb](26.05.28-ery-batch_correction%28TODO%29.ipynb) | unkown |  | 2026-05-28 |
| [26.05.19-ery-moscot.ipynb](26.05.19-ery-moscot.ipynb) | unkown |  | 2026-05-19 |
| [26.05.09-waterflow_analysis.ipynb](26.05.09-waterflow_analysis.ipynb) | unkown |  | 2026-05-09 |
| [26.04.15-cellxgene-cafe_dataset.ipynb](26.04.15-cellxgene-cafe_dataset.ipynb) | unkown |  | 2026-04-15 |
| [26.04.15-cellxgene-cafe.ipynb](26.04.15-cellxgene-cafe.ipynb) | unkown |  | 2026-04-15 |
| [26.03.20-figure1.D_downstream.ipynb](26.03.20-figure1.D_downstream.ipynb) | unkown |  | 2026-03-20 |
| [26.03.13-new_dataset_instruction.ipynb](26.03.13-new_dataset_instruction.ipynb) | unkown |  | 2026-03-13 |
| [26.03.11-plot_gene_trends.ipynb](26.03.11-plot_gene_trends.ipynb) | unkown |  | 2026-03-11 |
| [26.03.10-generate_notebook_index.ipynb](26.03.10-generate_notebook_index.ipynb) | unkown |  | 2026-03-10 |
| [26.02.02-subset_trajectory.ipynb](26.02.02-subset_trajectory.ipynb) | unkown |  | 2026-02-02 |
| [26.01.30-milestone_figure.ipynb](26.01.30-milestone_figure.ipynb) | unkown |  | 2026-01-30 |
| [26.01.29-subset_trajectory.ipynb](26.01.29-subset_trajectory.ipynb) | unkown |  | 2026-01-29 |
| [26.01.28-metric_feature_simulation.ipynb](26.01.28-metric_feature_simulation.ipynb) | unkown |  | 2026-01-28 |
| [26.01.28-metric_feature.ipynb](26.01.28-metric_feature.ipynb) | unkown |  | 2026-01-28 |
| [26.01.28-metric_cluster.ipynb](26.01.28-metric_cluster.ipynb) | unkown |  | 2026-01-28 |
| [26.01.20-metric_embedding.ipynb](26.01.20-metric_embedding.ipynb) | unkown |  | 2026-01-20 |
| [25.12.31-figure1.C_viusalization.ipynb](25.12.31-figure1.C_viusalization.ipynb) | unkown |  | 2025-12-31 |
| [25.12.23-conda_env_export.ipynb](25.12.23-conda_env_export.ipynb) | unkown |  | 2025-12-23 |
| [25.12.19-scan_method_to_get_prior_information.ipynb](25.12.19-scan_method_to_get_prior_information.ipynb) | unkown |  | 2025-12-19 |
| [25.12.19-plot_pie.ipynb](25.12.19-plot_pie.ipynb) | unkown |  | 2025-12-19 |
| [25.12.19-method_metadata.ipynb](25.12.19-method_metadata.ipynb) | unkown |  | 2025-12-19 |
| [25.12.17-cellxgene_scvelo_pancreas.ipynb](25.12.17-cellxgene_scvelo_pancreas.ipynb) | unkown |  | 2025-12-17 |
| [25.12.15-atlas_time_series_story.ipynb](25.12.15-atlas_time_series_story.ipynb) | unkown |  | 2025-12-15 |
| [25.12.12-atlas_time_wrapper_test.ipynb](25.12.12-atlas_time_wrapper_test.ipynb) | unkown |  | 2025-12-12 |
| [25.12.08-atlas_stavia.ipynb](25.12.08-atlas_stavia.ipynb) | unkown |  | 2025-12-08 |
| [25.12.08-atlas.ipynb](25.12.08-atlas.ipynb) | unkown |  | 2025-12-08 |
| [25.12.02-test_colab_env.ipynb](25.12.02-test_colab_env.ipynb) | unkown |  | 2025-12-02 |
| [25.12.02-plot_stream.ipynb](25.12.02-plot_stream.ipynb) | unkown |  | 2025-12-02 |
| [25.11.26-plot_trajectory_optimization.ipynb](25.11.26-plot_trajectory_optimization.ipynb) | unkown |  | 2025-11-26 |
| [25.11.26-multiscale_simplify.ipynb](25.11.26-multiscale_simplify.ipynb) | unkown |  | 2025-11-26 |
| [25.11.19-plot_overview.ipynb](25.11.19-plot_overview.ipynb) | unkown |  | 2025-11-19 |
| [25.11.18-problem_cellrank_sovle.ipynb](25.11.18-problem_cellrank_sovle.ipynb) | unkown |  | 2025-11-18 |
| [25.11.18-problem_cellrank_run.ipynb](25.11.18-problem_cellrank_run.ipynb) | unkown |  | 2025-11-18 |
| [25.11.07-add_trajectory_h5ad_scvelo.ipynb](25.11.07-add_trajectory_h5ad_scvelo.ipynb) | unkown |  | 2025-11-07 |
| [25.11.06-pancreas_information.ipynb](25.11.06-pancreas_information.ipynb) | unkown |  | 2025-11-06 |
| [25.11.05-problem_dynamo_visualization_solve.ipynb](25.11.05-problem_dynamo_visualization_solve.ipynb) | unkown |  | 2025-11-05 |
| [25.11.05-problem_dynamo_visualization.ipynb](25.11.05-problem_dynamo_visualization.ipynb) | unkown |  | 2025-11-05 |
| [25.10.31-visualization_speed_up.ipynb](25.10.31-visualization_speed_up.ipynb) | unkown |  | 2025-10-31 |
| [25.10.29-problem_stavia_visualization_pancreas_cellrank.ipynb](25.10.29-problem_stavia_visualization_pancreas_cellrank.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_stavia_visualization.ipynb](25.10.29-problem_stavia_visualization.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_pyrovelocity_run.ipynb](25.10.29-problem_pyrovelocity_run.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_celldancer_visualization_solve.ipynb](25.10.29-problem_celldancer_visualization_solve.ipynb) | unkown |  | 2025-10-29 |
| [25.10.29-problem_celldancer_visualization.ipynb](25.10.29-problem_celldancer_visualization.ipynb) | unkown |  | 2025-10-29 |
| [25.10.27-metric_fix.ipynb](25.10.27-metric_fix.ipynb) | unkown |  | 2025-10-27 |
| [25.10.27-data_preview.ipynb](25.10.27-data_preview.ipynb) | unkown |  | 2025-10-27 |
| [25.10.24-conda_env_run.ipynb](25.10.24-conda_env_run.ipynb) | unkown |  | 2025-10-24 |
| [25.10.23-methods_run_docker.ipynb](25.10.23-methods_run_docker.ipynb) | unkown |  | 2025-10-23 |
| [25.10.23-docker_gpu_test.ipynb](25.10.23-docker_gpu_test.ipynb) | unkown |  | 2025-10-23 |
| [25.10.20-stavia_docker.ipynb](25.10.20-stavia_docker.ipynb) | unkown |  | 2025-10-20 |
| [25.10.20-stavia_conda.ipynb](25.10.20-stavia_conda.ipynb) | unkown |  | 2025-10-20 |
| [25.10.17-trajectory_visualization.ipynb](25.10.17-trajectory_visualization.ipynb) | unkown |  | 2025-10-17 |
| [25.10.17-trajectory_history_write&read.ipynb](25.10.17-trajectory_history_write%26read.ipynb) | unkown |  | 2025-10-17 |
| [25.10.15-unitvelo.ipynb](25.10.15-unitvelo.ipynb) | unkown |  | 2025-10-15 |
| [25.10.14-celldancer_velocity_wrapper_projection.ipynb](25.10.14-celldancer_velocity_wrapper_projection.ipynb) | unkown |  | 2025-10-14 |
| [25.10.14-celldancer.ipynb](25.10.14-celldancer.ipynb) | unkown |  | 2025-10-14 |
| [25.10.13-pyrovelocity.ipynb](25.10.13-pyrovelocity.ipynb) | unkown |  | 2025-10-13 |
| [25.09.26-scan&statistic_methods.ipynb](25.09.26-scan%26statistic_methods.ipynb) | unkown |  | 2025-09-26 |
| [25.09.26-dynamo.ipynb](25.09.26-dynamo.ipynb) | unkown |  | 2025-09-26 |
| [25.09.24-velocity_wrapper_optimized.ipynb](25.09.24-velocity_wrapper_optimized.ipynb) | unkown |  | 2025-09-24 |
| [25.09.24-veloae.ipynb](25.09.24-veloae.ipynb) | unkown |  | 2025-09-24 |
| [25.09.18-velocity_compairson.ipynb](25.09.18-velocity_compairson.ipynb) | unkown |  | 2025-09-18 |
| [25.09.17-pseudo_velocity&metric.ipynb](25.09.17-pseudo_velocity%26metric.ipynb) | unkown |  | 2025-09-17 |
| [25.09.16-scan_method.ipynb](25.09.16-scan_method.ipynb) | unkown |  | 2025-09-16 |
| [25.09.15-docker_optimize.ipynb](25.09.15-docker_optimize.ipynb) | unkown |  | 2025-09-15 |
| [25.09.11-recognize_prior_infomation.ipynb](25.09.11-recognize_prior_infomation.ipynb) | unkown |  | 2025-09-11 |
| [25.09.04-pseudotime_correlation.ipynb](25.09.04-pseudotime_correlation.ipynb) | unkown |  | 2025-09-04 |
| [25.07.24-raytune_scvelo.ipynb](25.07.24-raytune_scvelo.ipynb) | unkown |  | 2025-07-24 |
| [25.07.24-raytune_paga.ipynb](25.07.24-raytune_paga.ipynb) | unkown |  | 2025-07-24 |
| [25.07.20-dev_palantir_bonemarrow.ipynb](25.07.20-dev_palantir_bonemarrow.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_erythroid_lineage_500_bak.ipynb](25.07.20-dev_erythroid_lineage_500_bak.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_erythroid_lineage_500.ipynb](25.07.20-dev_erythroid_lineage_500.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_cellrank_simulation.ipynb](25.07.20-dev_cellrank_simulation.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_cellrank_simulation-palantir.ipynb](25.07.20-dev_cellrank_simulation-palantir.ipynb) | unkown | palantir | 2025-07-20 |
| [25.07.20-dev_cellrank_simulation-cellrank.ipynb](25.07.20-dev_cellrank_simulation-cellrank.ipynb) | unkown | cellrank | 2025-07-20 |
| [25.07.20-dev_cellrank_pancrease_500.ipynb](25.07.20-dev_cellrank_pancrease_500.ipynb) | unkown |  | 2025-07-20 |
| [25.07.20-dev_cellrank_bonemarrow_500.ipynb](25.07.20-dev_cellrank_bonemarrow_500.ipynb) | unkown |  | 2025-07-20 |
| [25.07.19-cellxgene_scvelo_pancreas.ipynb](25.07.19-cellxgene_scvelo_pancreas.ipynb) | unkown |  | 2025-07-19 |
| [25.07.19-cellxgene_cellrank_simulation_new_cxgxf.ipynb](25.07.19-cellxgene_cellrank_simulation_new_cxgxf.ipynb) | unkown |  | 2025-07-19 |
| [25.07.19-cellxgene_cellrank_simulation_new.ipynb](25.07.19-cellxgene_cellrank_simulation_new.ipynb) | unkown |  | 2025-07-19 |
| [25.07.19-cellxgene_cellrank_simulation.ipynb](25.07.19-cellxgene_cellrank_simulation.ipynb) | unkown |  | 2025-07-19 |
| [25.07.16-test_write_h5ad.ipynb](25.07.16-test_write_h5ad.ipynb) | unkown |  | 2025-07-16 |
| [25.07.16-test_write.ipynb](25.07.16-test_write.ipynb) | unkown |  | 2025-07-16 |
| [25.07.16-test_read.ipynb](25.07.16-test_read.ipynb) | unkown |  | 2025-07-16 |
| [25.07.16-test_plot.ipynb](25.07.16-test_plot.ipynb) | unkown |  | 2025-07-16 |

</details>

<!-- notebook-index:end -->
