# Miniature camera lens, 7 elements, 6.328 mm

- lens: US12510733B2/table-13
- source: US12510733B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.328
- half_field_deg: 42.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.328 mm, with a half field
of 42.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.356 | 0.902 | 1.544 / 56.1 | element 1, asphere |
| 2 | 7.573 | 0.151 | air | asphere |
| 3 | 9.373 | 0.281 | 1.680 / 18.4 | element 2, asphere |
| 4 | 5.175 | 0.339 | air | asphere |
| 5 | 11.035 | 0.348 | 1.544 / 56.1 | element 3, asphere |
| 6 | 64.641 | 0.341 | air | asphere |
| 7 | -30.698 | 0.314 | 1.680 / 18.4 | element 4, asphere |
| 8 | 63.186 | 0.329 | air | asphere |
| 9 | 31.536 | 0.331 | 1.614 / 25.9 | element 5, asphere |
| 10 | 16.843 | 0.542 | air | asphere |
| 11 | 4.363 | 0.672 | 1.567 / 38.0 | element 6, asphere |
| 12 | 269.113 | 1.048 | air | asphere |
| 13 | 7.901 | 0.42 | 1.535 / 56.1 | element 7, asphere |
| 14 | 1.936 | 0.206 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 16 | infinity | 0.774 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.527448 | -1.443E-03 | 2.9693E-02 | -7.465E-02 | 1.3574E-01 | -1.86223E-01 | 1.97896E-01 | -1.62211E-01 | 1.01002E-01 | -4.6905E-02 | 1.5883E-02 | -3.794E-03 | 6.05E-04 | -5.8E-05 | 2E-06 |
| 2 | -0.361543 | -5.095E-03 | -1.685E-03 | 2.7959E-02 | -1.01667E-01 | 2.3448E-01 | -3.65822E-01 | 3.98606E-01 | -3.09081E-01 | 1.71613E-01 | -6.7744E-02 | 1.856E-02 | -3.354E-03 | 3.59E-04 | -1.7E-05 |
| 3 | 17.713365 | -9.169E-03 | -3.4412E-02 | 2.08341E-01 | -6.10798E-01 | 1.201924E+00 | -1.678229E+00 | 1.70573E+00 | -1.27592E+00 | 7.02043E-01 | -2.80564E-01 | 7.9146E-02 | -1.4923E-02 | 1.686E-03 | -8.6E-05 |
| 4 | 5.777454 | -1.4801E-02 | 2.694E-02 | -2.2373E-02 | -1.49969E-01 | 8.16638E-01 | -2.008583E+00 | 3.020408E+00 | -3.004664E+00 | 2.025627E+00 | -9.20011E-01 | 2.71609E-01 | -4.7917E-02 | 4.126E-03 | -8E-05 |
| 5 | -3.326171 | -1.944E-02 | -2.9561E-02 | 3.84655E-01 | -2.077231E+00 | 6.663288E+00 | -1.4224343E+01 | 2.1256984E+01 | -2.2760198E+01 | 1.7570622E+01 | -9.699041E+00 | 3.732165E+00 | -9.5025E-01 | 1.43771E-01 | -9.78E-03 |
| 6 | -96.867181 | -1.444E-02 | -7.59E-03 | -3.39806E-01 | 2.466632E+00 | -8.910946E+00 | 2.011529E+01 | -3.0712966E+01 | 3.2853583E+01 | 2.4934978E+01 | 1.3371025E+01 | -4.953078E+00 | 1.20574E+00 | -1.73522E-01 | 1.1184E-02 |
| 7 | -1.449414 | -2.7545E-02 | -1.00417E-01 | 3.77556E-01 | -6.07269E-01 | -4.78342E-01 | 4.042131E+00 | -8.604481E+00 | 1.0590282E+01 | -8.539676E+00 | 4.665216E+00 | -1.717149E+00 | 4.08744E-01 | -5.6899E-02 | 3.52E-03 |
| 8 | -95.40875 | -6.6355E-02 | 1.6863E-01 | -5.17024E-01 | 1.026063E+00 | -1.347623E+00 | 1.133767E+00 | -5.30066E-01 | 1.9985E-02 | 1.51818E-01 | -1.09839E-01 | 4.0958E-02 | -8.989E-03 | 1.103E-03 | -5.9E-05 |
| 9 | -52.65275 | -1.05916E-01 | 1.07908E-01 | -5.1265E-02 | -1.617E-01 | 4.79028E-01 | -6.74695E-01 | 6.03839E-01 | -3.70151E-01 | 1.59442E-01 | -4.8301E-02 | 1.0081E-02 | -1.38E-03 | 1.11E-04 | -4E-06 |
| 10 | 12.020981 | -1.24825E-01 | 8.9668E-02 | -4.1509E-02 | -3.3237E-02 | 8.9416E-02 | -8.9853E-02 | 5.4727E-02 | -2.2264E-02 | 6.252E-03 | -1.218E-03 | 1.62E-04 | -1.4E-05 | 1E-06 | 0 |
| 11 | -17.40017 | -1.7843E-02 | 6.966E-03 | -9.691E-03 | 6.298E-03 | -3.395E-03 | 1.629E-03 | -6.16E-04 | 1.65E-04 | -3E-05 | 4E-06 | 0 | 0 | 0 | 0 |
| 12 | -57.936364 | -9.494E-03 | 1.9014E-02 | -2.1225E-02 | 1.2458E-02 | -5.016E-03 | 1.509E-03 | -3.47E-04 | 6.1E-05 | -8E-06 | 1E-06 | 0 | 0 | 0 | 0 |
| 13 | -7.625581 | -2.02179E-01 | 1.29475E-01 | -6.131E-02 | 2.0438E-02 | -4.737E-03 | 7.78E-04 | -9.2E-05 | 8E-06 | -1E-06 | 0 | 0 | 0 | 0 | 0 |
| 14 | -9.05047 | -9.8464E-02 | 5.8911E-02 | -2.4875E-02 | 7.263E-03 | -1.501E-03 | 2.25E-04 | -2.5E-05 | 2E-06 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.328 | mm | 0.0253 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.73 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
