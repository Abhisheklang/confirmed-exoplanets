---
license: other
task_categories:
- tabular-classification
- tabular-regression
language:
- en
tags:
- exoplanets
- astronomy
- nasa
size_categories:
- 1K<n<10K
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train.csv
  - split: test
    path: data/test.csv
---

# Confirmed Exoplanets

6,488 confirmed exoplanets, one row per planet, cleaned for tabular ML. Snapshot taken 2026-12-29.

Train: 5,190 rows. Test: 1,298 rows. Split is deterministic, seed 42, stratified by discovery method.

## Source

NASA Exoplanet Archive, Planetary Systems Composite Parameters table (`pscomppars`), queried through TAP on 2026-12-29.

This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.

Data are compiled by the archive from published literature. This dataset is a cleaned snapshot, not original observations. Cite the archive and the original reference for any specific value. Not affiliated with or endorsed by NASA, Caltech or IPAC.

Composite table note: values in one row can come from different papers and may not be mutually consistent.

## Columns

planet_name, host_star, num_stars, num_planets, discovery_method, discovery_year, discovery_facility, orbital_period_days, semi_major_axis_au, radius_earth, mass_earth, equilibrium_temp_k, star_temp_k, star_radius_solar, star_mass_solar, star_metallicity_dex, distance_pc, ra_deg, dec_deg.

Derived columns: log_orbital_period_days, log_radius_earth, log_mass_earth, distance_ly, radius_class.

radius_class: earth-size under 1.25 Earth radii, super-earth under 2, sub-neptune under 4, neptune-size under 10, jupiter-size 10 and above.

Missing values are left empty. Highest missing rate is star_metallicity_dex at 10.91%.

## Use

Examples: predict radius_class or discovery_method, regress radius or mass, study discovery trends by year and facility.

Discovery method is imbalanced: Transit 4,803 rows, Radial Velocity 1,207, all other methods under 300 each.

## Rebuild

Run `scripts/build_dataset.py` after downloading a fresh `data/raw_pscomppars.csv` from the TAP query in `SOURCE.md`.

Profile: https://huggingface.co/AbhishekLang
GitHub: https://github.com/Abhisheklang
Repository: https://github.com/Abhisheklang/confirmed-exoplanets
