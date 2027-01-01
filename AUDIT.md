# Audit of the nodes of the mne plugin

Generated on 2026-12-30 with mne 1.13.2 by `tests/run_function_node_audit.py`.

Every node is rendered in a node viewer and executed with its default parameters and inputs from the tiny_bids dataset of mne-nodes and its test derivatives (see `tests/audit_data.py`), with a timeout of 300 s. Only the 1089 nodes that pass, and those that need external software and were tested manually, are in the configuration; the others are listed below until they are fixed.

## Summary

| Result | Nodes |
| --- | ---: |
| Audited | 1144 |
| Kept in the configuration | 1094 |
| Failed to render | 0 |
| Executed without errors | 1089 |
| Kept, needs external software and was tested manually | 5 |
| Failed | 36 |
| Not executed, test data could not be computed | 6 |
| Not executed | 8 |

## Kept, needs external software and was tested manually

| Node | Reason |
| --- | --- |
| `convert_flash_mris` | Needs FreeSurfer; tested manually. |
| `create_default_subject` | Needs FreeSurfer; tested manually. |
| `make_flash_bem` | Needs FreeSurfer; tested manually. |
| `make_scalp_surfaces` | Needs FreeSurfer; tested manually. |
| `make_watershed_bem` | Needs FreeSurfer; tested manually. |

## Failed

| Node | Reason |
| --- | --- |
| `AverageTFR.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.tfr.AverageTFR'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `AverageTFRArray.add_reference_channels` | RuntimeError: Average reference already applied to data. (reference.py:257 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `BaseTFR.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.tfr.AverageTFR'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `Brain.set_silhouette_line_width` | RuntimeError: Could not find neighbor for vertex 2562 / 10242. (surface.py:1277 _create_surf_spacing <- surface.py:1232 _decimate_surface_ico_oct <- _brain.py:4069 _add_silhouette) |
| `Dipole.time_as_index` | AttributeError: 'Dipole' object has no attribute 'info' (mixin.py:552 time_as_index <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `DipoleFixed.crop` | AttributeError: 'DipoleFixed' object has no attribute '_raw_times' (mixin.py:684 crop <- <decorator-gen-164>:12 crop <- function_calls.py:82 call_function) |
| `DipoleFixed.decimate` | TypeError: inst must be an instance of BaseEpochs, Evoked, or BaseTFR, got <class 'mne.dipole.DipoleFixed'> instead. (check.py:703 _validate_type <- mixin.py:730 decimate <- <decorator-gen-165>:12 decimate) |
| `Epochs.reconstruct_proj` | AttributeError: 'EpochsFIF' object has no attribute 'data' (proj.py:677 reconstruct_proj <- <decorator-gen-24>:12 reconstruct_proj <- function_calls.py:82 call_function) |
| `EpochsSpectrum.add_channels` | ValueError: All data dimensions except channels must match, got [366 13] != [ 1 13] (channels.py:738 add_channels <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `EpochsSpectrum.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.spectrum.EpochsSpectrum'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `EpochsSpectrumArray.add_channels` | ValueError: All data dimensions except channels must match, got [366 13] != [ 1 13] (channels.py:738 add_channels <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `EpochsSpectrumArray.add_reference_channels` | RuntimeError: Average reference already applied to data. (reference.py:257 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `EpochsSpectrumArray.to_data_frame` | ValueError: cannot reshape array of size 42822 into shape (366,9) (spectrum.py:1053 to_data_frame <- <decorator-gen-177>:12 to_data_frame <- function_calls.py:82 call_function) |
| `EpochsTFR.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.tfr.EpochsTFR'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `EpochsTFRArray.add_reference_channels` | RuntimeError: Average reference already applied to data. (reference.py:257 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `MixedSourceEstimate.transform` | AttributeError: 'MixedSourceEstimate' object has no attribute 'lh_vertno' (source_estimate.py:1424 transform <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `MixedVectorSourceEstimate.apply_hilbert` | IndexError: index 3 is out of bounds for axis 1 with size 3 (filter.py:2821 apply_hilbert <- <decorator-gen-161>:12 apply_hilbert <- function_calls.py:82 call_function) |
| `MixedVectorSourceEstimate.to_data_frame` | ValueError: Must pass 2-d input. shape=(46, 3, 212) (construction.py:549 _ensure_2d <- construction.py:277 ndarray_to_mgr <- frame.py:814 __init__) |
| `MixedVectorSourceEstimate.transform` | AttributeError: 'MixedVectorSourceEstimate' object has no attribute 'lh_vertno' (source_estimate.py:1424 transform <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `Raw.reconstruct_proj` | AttributeError: 'Raw' object has no attribute 'data' (proj.py:677 reconstruct_proj <- <decorator-gen-24>:12 reconstruct_proj <- function_calls.py:82 call_function) |
| `RawTFR.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.tfr.RawTFR'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `RawTFRArray.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.tfr.RawTFRArray'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `SSD.fit` | AttributeError: 'SSD' object has no attribute 'R_func' (base.py:230 fit <- ssd.py:268 fit <- function_calls.py:82 call_function) |
| `SSD.fit_transform` | AttributeError: 'SSD' object has no attribute 'R_func' (base.py:230 fit <- ssd.py:268 fit <- base.py:907 fit_transform) |
| `Spectrum.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.spectrum.Spectrum'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `SpectrumArray.add_reference_channels` | TypeError: inst should be Raw, Epochs, or Evoked instead of <class 'mne.time_frequency.spectrum.SpectrumArray'>. (reference.py:275 add_reference_channels <- channels.py:814 add_reference_channels <- function_calls.py:82 call_function) |
| `VectorSourceEstimate.apply_hilbert` | IndexError: index 3 is out of bounds for axis 1 with size 3 (filter.py:2821 apply_hilbert <- <decorator-gen-161>:12 apply_hilbert <- function_calls.py:82 call_function) |
| `VectorSourceEstimate.to_data_frame` | ValueError: Must pass 2-d input. shape=(46, 3, 132) (construction.py:549 _ensure_2d <- construction.py:277 ndarray_to_mgr <- frame.py:814 __init__) |
| `VolSourceEstimate.transform` | AttributeError: 'VolSourceEstimate' object has no attribute 'lh_vertno' (source_estimate.py:1424 transform <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `VolVectorSourceEstimate.apply_hilbert` | IndexError: index 3 is out of bounds for axis 1 with size 3 (filter.py:2821 apply_hilbert <- <decorator-gen-161>:12 apply_hilbert <- function_calls.py:82 call_function) |
| `VolVectorSourceEstimate.to_data_frame` | ValueError: Must pass 2-d input. shape=(46, 3, 80) (construction.py:549 _ensure_2d <- construction.py:277 ndarray_to_mgr <- frame.py:814 __init__) |
| `VolVectorSourceEstimate.transform` | AttributeError: 'VolVectorSourceEstimate' object has no attribute 'lh_vertno' (source_estimate.py:1424 transform <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `Xdawn.inverse_transform` | NotImplementedError: See Xdawn.apply() (xdawn.py:584 inverse_transform <- function_calls.py:82 call_function <- run_function_node_audit.py:281 run) |
| `XdawnTransformer.fit` | AttributeError: 'XdawnTransformer' object has no attribute 'R_func' (base.py:245 fit <- xdawn.py:192 fit <- function_calls.py:82 call_function) |
| `compute_fine_calibration` | RuntimeError: No usable segments found (_fine_cal.py:202 compute_fine_calibration <- <decorator-gen-538>:12 compute_fine_calibration <- function_calls.py:82 call_function) |
| `extract_chpi_locs_kit` | TypeError: raw must be an instance of RawKIT, got <class 'mne.io.fiff.raw.Raw'> instead. (check.py:703 _validate_type <- chpi.py:277 extract_chpi_locs_kit <- <decorator-gen-602>:12 extract_chpi_locs_kit) |

## Not executed, test data could not be computed

| Node | Reason |
| --- | --- |
| `SSD.apply` | SSD.fit: AttributeError: 'SSD' object has no attribute 'R_func' (base.py:230 fit <- ssd.py:268 fit <- function_calls.py:82 call_function) |
| `SSD.get_spectral_ratio` | SSD.fit: AttributeError: 'SSD' object has no attribute 'R_func' (base.py:230 fit <- ssd.py:268 fit <- function_calls.py:82 call_function) |
| `SSD.inverse_transform` | SSD.fit: AttributeError: 'SSD' object has no attribute 'R_func' (base.py:230 fit <- ssd.py:268 fit <- function_calls.py:82 call_function) |
| `SSD.transform` | SSD.fit: AttributeError: 'SSD' object has no attribute 'R_func' (base.py:230 fit <- ssd.py:268 fit <- function_calls.py:82 call_function) |
| `XdawnTransformer.inverse_transform` | XdawnTransformer.fit: AttributeError: 'XdawnTransformer' object has no attribute 'R_func' (base.py:245 fit <- xdawn.py:192 fit <- function_calls.py:82 call_function) |
| `XdawnTransformer.transform` | XdawnTransformer.fit: AttributeError: 'XdawnTransformer' object has no attribute 'R_func' (base.py:245 fit <- xdawn.py:192 fit <- function_calls.py:82 call_function) |

## Not executed

| Node | Reason |
| --- | --- |
| `data_path` | Downloads the EyeLink dataset. |
| `fetch_aparc_sub_parcellation` | Downloads a parcellation. |
| `fetch_data` | Downloads the temazepam sleep dataset. |
| `fetch_file` | Downloads a file of the ERP CORE dataset. |
| `fetch_hcp_mmp_parcellation` | Downloads a parcellation. |
| `fetch_infant_template` | Downloads infant templates. |
| `fetch_phantom` | Downloads a phantom dataset. |
| `load_data` | Downloads the LIMO dataset. |

## Covered by the plot node

The `plot` node of mne-nodes shows the same plots, so these are no nodes of their own.

`AverageTFR.plot`, `AverageTFR.plot_joint`, `AverageTFR.plot_topo`, `AverageTFR.plot_topomap`, `AverageTFRArray.plot`, `AverageTFRArray.plot_joint`, `AverageTFRArray.plot_topo`, `AverageTFRArray.plot_topomap`, `BaseTFR.plot`, `BaseTFR.plot_joint`, `BaseTFR.plot_topo`, `BaseTFR.plot_topomap`, `CSP.plot_filters`, `CSP.plot_patterns`, `Calibration.plot`, `Covariance.plot`, `Covariance.plot_topomap`, `CrossSpectralDensity.plot`, `DigMontage.plot`, `Dipole.plot_amplitudes`, `Dipole.plot_locations`, `DipoleFixed.plot`, `EOGRegression.plot`, `Epochs.plot`, `Epochs.plot_drop_log`, `Epochs.plot_image`, `Epochs.plot_projs_topomap`, `Epochs.plot_psd`, `Epochs.plot_psd_topo`, `Epochs.plot_psd_topomap`, `Epochs.plot_sensors`, `Epochs.plot_topo_image`, `EpochsSpectrum.plot`, `EpochsSpectrum.plot_topo`, `EpochsSpectrum.plot_topomap`, `EpochsSpectrumArray.plot`, `EpochsSpectrumArray.plot_topo`, `EpochsSpectrumArray.plot_topomap`, `EpochsTFR.plot`, `EpochsTFR.plot_joint`, `EpochsTFR.plot_topo`, `EpochsTFR.plot_topomap`, `EpochsTFRArray.plot`, `EpochsTFRArray.plot_joint`, `EpochsTFRArray.plot_topo`, `EpochsTFRArray.plot_topomap`, `Evoked.plot`, `Evoked.plot_field`, `Evoked.plot_image`, `Evoked.plot_joint`, `Evoked.plot_projs_topomap`, `Evoked.plot_psd`, `Evoked.plot_psd_topo`, `Evoked.plot_psd_topomap`, `Evoked.plot_sensors`, `Evoked.plot_topo`, `Evoked.plot_topomap`, `Evoked.plot_white`, `ICA.plot_components`, `ICA.plot_overlay`, `ICA.plot_properties`, `ICA.plot_scores`, `ICA.plot_sources`, `Info.plot_sensors`, `Layout.plot`, `MixedSourceEstimate.plot`, `MixedVectorSourceEstimate.plot`, `Projection.plot_topomap`, `Raw.plot`, `Raw.plot_projs_topomap`, `Raw.plot_psd`, `Raw.plot_psd_topo`, `Raw.plot_psd_topomap`, `Raw.plot_sensors`, `RawTFR.plot`, `RawTFR.plot_joint`, `RawTFR.plot_topo`, `RawTFR.plot_topomap`, `RawTFRArray.plot`, `RawTFRArray.plot_joint`, `RawTFRArray.plot_topo`, `RawTFRArray.plot_topomap`, `SPoC.plot_filters`, `SPoC.plot_patterns`, `SourceEstimate.plot`, `SourceSpaces.plot`, `SpatialFilter.plot_filters`, `SpatialFilter.plot_patterns`, `SpatialFilter.plot_scree`, `Spectrum.plot`, `Spectrum.plot_topo`, `Spectrum.plot_topomap`, `SpectrumArray.plot`, `SpectrumArray.plot_topo`, `SpectrumArray.plot_topomap`, `VectorSourceEstimate.plot`, `VolSourceEstimate.plot_3d`, `plot_alignment`, `plot_bem`, `plot_bridged_electrodes`, `plot_ch_adjacency`, `plot_chpi_snr`, `plot_compare_evokeds`, `plot_cov`, `plot_csd`, `plot_drop_log`, `plot_epochs`, `plot_epochs_image`, `plot_epochs_psd_topomap`, `plot_events`, `plot_evoked`, `plot_evoked_field`, `plot_evoked_image`, `plot_evoked_joint`, `plot_evoked_topomap`, `plot_evoked_white`, `plot_filter`, `plot_gaze`, `plot_head_positions`, `plot_ica_components`, `plot_ica_overlay`, `plot_ica_properties`, `plot_ica_scores`, `plot_ica_sources`, `plot_layout`, `plot_montage`, `plot_projs_joint`, `plot_projs_topomap`, `plot_raw`, `plot_regression_weights`, `plot_snr_estimate`, `plot_source_estimates`, `plot_sparse_source_estimates`, `plot_tfr_topomap`, `plot_topo_image_epochs`, `plot_vector_source_estimates`

## Selected but not generated

These API objects of the placeholders cannot be nodes.

| Object | Reason |
| --- | --- |
| `mne.datasets:fetch_dataset` | Invalid documented output 'data_path' in fetch_dataset; specify output names in the placeholder. |
| `mne.time_frequency:EpochsTFR.iter_evoked` | EpochsTFR.iter_evoked is not a supported synchronous function or class; use a wrapper function. |
| `mne.time_frequency:EpochsTFRArray.iter_evoked` | EpochsTFRArray.iter_evoked is not a supported synchronous function or class; use a wrapper function. |
| `mne:Epochs.iter_evoked` | Epochs.iter_evoked is not a supported synchronous function or class; use a wrapper function. |
| `mne:Info.from_json_dict` | Static and class methods require a wrapper function. |
| `mne:MixedSourceEstimate.bin` | Unsupported default for MixedSourceEstimate.bin.func; use a wrapper function. |
| `mne:MixedVectorSourceEstimate.bin` | Unsupported default for MixedVectorSourceEstimate.bin.func; use a wrapper function. |
| `mne:SourceEstimate.bin` | Unsupported default for SourceEstimate.bin.func; use a wrapper function. |
| `mne:VectorSourceEstimate.bin` | Unsupported default for VectorSourceEstimate.bin.func; use a wrapper function. |
| `mne:VolSourceEstimate.bin` | Unsupported default for VolSourceEstimate.bin.func; use a wrapper function. |
| `mne:VolVectorSourceEstimate.bin` | Unsupported default for VolVectorSourceEstimate.bin.func; use a wrapper function. |

## Parameter types without a widget

These documented types are not recognized; their parameters use a generic widget.

| Type | Parameters |
| --- | --- |
| `SpatialImage` | base_image, bg_img, flash30, flash5, moving, static |
| `Forward` | forward, fwd, fwds, orig, src |
| `InverseOperator` | inv, inverse_operator, orig, src |
| `Figure3D` | fig, figure |
| `Figure` | fig, figure |
| `Normalize` | cnorm |
| `Untar` | processor |
| `Unzip` | processor |
| `BaseEstimator` | estimator |
| `events` | events |
| `Nifti1Image` | flash5_img |
| `Beamformer` | filters |
| `pair` | other |
| `DiffeomorphicMap` | sdr_morph |
| `SourceMorph` | src |
| `spmatrix` | adjacency |
| `Event` | event |
| `_Renderer` | renderer |
| `coo_array` | adjacency |
| `iterator of dict` | pts |

## Port aliases

Port names that accept the data of a class, derived from the API.

<details><summary>Aliases</summary>

| Port | Aliases |
| --- | --- |
| `acqparserfif` |  |
| `affinemap` | pre_affine |
| `annotations` |  |
| `averagetfr` | all_inst, all_tfr, tfr |
| `averagetfrarray` |  |
| `axes` | ax |
| `axes3d` | axes |
| `baseestimator` | estimator |
| `basetfr` |  |
| `beamformer` | filters |
| `bihemilabel` | label, labels |
| `brain` | fig |
| `calibration` |  |
| `clickableimage` |  |
| `colormap` | cmap |
| `colormaprange` |  |
| `conductormodel` | bem, sphere |
| `contours` |  |
| `coregistration` |  |
| `covariance` | cov, data_cov, inst, noise_cov, orig, signal_cov |
| `crossspectraldensity` | csd, noise_csd |
| `csp` |  |
| `dataframe` | metadata |
| `diffeomorphicmap` | sdr_morph |
| `digmontage` | montage |
| `dipole` | dipoles |
| `dipolefixed` |  |
| `ems` |  |
| `eogregression` | model |
| `epochs` | epochs_list, evoked, inst |
| `epochsarray` |  |
| `epochsspectrum` |  |
| `epochsspectrumarray` |  |
| `epochstfr` | epochs_tfr, tfr |
| `epochstfrarray` |  |
| `evoked` | all_evoked, all_inst, epochs, evokeds, inst |
| `evokedarray` |  |
| `evokedfield` |  |
| `false` | adjacency |
| `figure` | fig |
| `figure3d` | fig, figure |
| `figureclosing` |  |
| `filterestimator` |  |
| `forward` | fwd, fwds, src |
| `generalizingestimator` |  |
| `generator` | rng |
| `gradientremover` |  |
| `hedannotations` |  |
| `ica` | icas |
| `info` | info_from, info_to, montage, pos |
| `inverseoperator` | inv, inverse_operator, src |
| `label` | idx, labels, lh, rh |
| `layeredmesh` |  |
| `layout` |  |
| `linearmodel` |  |
| `mixedsourceestimate` |  |
| `mixedvectorsourceestimate` | stc |
| `nifti1image` | flash5_img |
| `normalize` | cnorm |
| `playbackspeed` |  |
| `projection` | projs |
| `psdestimator` |  |
| `randomstate` | random_state, rng, seed |
| `raw` | evoked, inst, other, raw_er, raw_event |
| `rawarray` |  |
| `rawkit` | raw |
| `rawtfr` | tfr |
| `rawtfrarray` |  |
| `receptivefield` |  |
| `report` |  |
| `scaler` |  |
| `slidingestimator` |  |
| `sourceestimate` | inst, src, stc, stcs, weights |
| `sourcemorph` | src |
| `sourcesimulator` | stc |
| `sourcespaces` | src, src_from, src_to, vertices |
| `spatialfilter` |  |
| `spatialimage` | base_image, bg_img, flash30, flash5, moving, static |
| `spectrum` | all_inst, all_spectrum |
| `spectrumarray` |  |
| `spoc` |  |
| `ssd` |  |
| `temporalfilter` |  |
| `timechange` |  |
| `timedelayingridge` |  |
| `timefrequency` |  |
| `transform` | destination, mri_head_t, trans |
| `true` | flash5 |
| `uievent` | event |
| `unsupervisedspatialfilter` |  |
| `untar` | processor |
| `unzip` | processor |
| `vectorizer` |  |
| `vectorsourceestimate` | stc |
| `vertexselect` |  |
| `volsourceestimate` |  |
| `volvectorsourceestimate` |  |
| `xdawn` |  |
| `xdawntransformer` |  |

</details>
