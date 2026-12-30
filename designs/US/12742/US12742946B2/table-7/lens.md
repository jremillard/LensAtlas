# Miniature camera lens, 9 elements, 5.681 mm, f/1.68

- lens: US12742946B2/table-7
- source: US12742946B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.681
- f_number: 1.68
- half_field_deg: 44.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 5.681 mm at f/1.68, with a
half field of 44.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5. The text puts it between the second and the third lens.
- F-number 1.68 (focal length divided by entrance pupil diameter).
- Half field: 44.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.31 | 0.948 | 1.544 / 56.0 | element 1, asphere |
| 2 | 8.57 | 0.161 | air | asphere |
| 3 | 11.59 | 0.279 | 1.680 / 18.2 | element 2, asphere |
| 4 | 5.25 | 0.294 | air | asphere |
| 5 | 17.43 | 0.363 | 1.535 / 55.7 | element 3, asphere |
| 6 | 71.53 | 0.122 | air | asphere |
| 7 | -712.20 | 0.353 | 1.614 / 25.9 | element 4, asphere |
| 8 | -69.21 | 0.117 | air | asphere |
| 9 | 24.30 | 0.332 | 1.567 / 37.4 | element 5, asphere |
| 10 | 20.80 | 0.435 | air | asphere |
| 11 | 24.14 | 0.287 | 1.635 / 24.0 | element 6, asphere |
| 12 | 4.53 | 0.1 | air | asphere |
| 13 | 4.11 | 0.51 | 1.544 / 56.0 | element 7, asphere |
| 14 | 7.04 | 0.122 | air | asphere |
| 15 | 2.54 | 0.491 | 1.567 / 37.4 | element 8, asphere |
| 16 | 13.11 | 0.975 | air | asphere |
| 17 | -20.79 | 0.289 | 1.535 / 55.7 | element 9, asphere |
| 18 | 2.88 | 0.25 | air | asphere |
| 19 | infinity | 0.21 | 1.5168 / 64.2 | filter or cover glass |
| 20 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.028 | 7E-03 | 4E-02 | -2.03E-01 | 6.26E-01 | -1.255E+00 | 1.723E+00 | -1.669E+00 | 1.16E+00 | -5.8E-01 | 2.07E-01 | -5.2E-02 | 8E-03 | -1E-03 | 0 |
| 2 | 6.897 | -1.2E-02 | -4.7E-02 | 2.75E-01 | -9.05E-01 | 1.981E+00 | -3.021E+00 | 3.287E+00 | -2.585E+00 | 1.472E+00 | -6.01E-01 | 1.71E-01 | -3.2E-02 | 4E-03 | 0 |
| 3 | 31.865 | -3.6E-02 | 1.16E-01 | -5.56E-01 | 2.04E+00 | -5.103E+00 | 8.954E+00 | -1.1274E+01 | 1.0297E+01 | -6.824E+00 | 3.245E+00 | -1.078E+00 | 2.37E-01 | -3.1E-02 | 2E-03 |
| 4 | 5.959 | -4E-03 | -1.4E-01 | 1.262E+00 | -6.098E+00 | 1.9254E+01 | -4.177E+01 | 6.4066E+01 | -7.0542E+01 | 5.5975E+01 | -3.1733E+01 | 1.2536E+01 | -3.278E+00 | 5.1E-01 | -3.6E-02 |
| 5 | 83.414 | -2.2E-02 | -3E-03 | 3.9E-02 | -2.93E-01 | 1.243E+00 | -3.322E+00 | 5.898E+00 | -7.164E+00 | 6.024E+00 | -3.489E+00 | 1.357E+00 | -3.35E-01 | 4.7E-02 | -3E-03 |
| 6 | 99 | -2.4E-02 | -3.2E-02 | 2.44E-01 | -9.59E-01 | 2.273E+00 | -3.507E+00 | 3.598E+00 | -2.398E+00 | 9.3E-01 | -1.02E-01 | -8.6E-02 | 4.6E-02 | -1E-02 | 1E-03 |
| 7 | 99 | -3.3E-02 | 1.16E-01 | -6.38E-01 | 2.403E+00 | -6.262E+00 | 1.1413E+01 | -1.4812E+01 | 1.3846E+01 | -9.336E+00 | 4.495E+00 | -1.506E+00 | 3.33E-01 | -4.4E-02 | 3E-03 |
| 8 | -96.716 | -3.6E-02 | 3.9E-02 | 3.6E-02 | -5.08E-01 | 1.658E+00 | -3.17E+00 | 4.039E+00 | -3.596E+00 | 2.274E+00 | -1.018E+00 | 3.16E-01 | -6.5E-02 | 8E-03 | 0 |
| 9 | 22.89 | -5.9E-02 | 4.5E-02 | -5.8E-02 | 3.5E-02 | -1E-02 | 5.1E-02 | -1.34E-01 | 1.64E-01 | -1.16E-01 | 5.2E-02 | -1.4E-02 | 2E-03 | 0 | 0 |
| 10 | 23.174 | -3.9E-02 | 5E-03 | 4E-02 | -1.59E-01 | 3.069E-01 | -3.98E-01 | 3.65E-01 | -2.46E-01 | 1.21E-01 | -4.3E-02 | 1.1E-02 | -2E-03 | 0 | 0 |
| 11 | 46.032 | -1.04E-01 | 1.23E-01 | -1.52E-01 | 2.18E-01 | -2.85E-01 | 2.69E-01 | -1.77E-01 | 8.2E-02 | -2.7E-02 | 6E-03 | -1E-03 | 0 | 0 | 0 |
| 12 | -2.323 | -1.5E-01 | 3.1E-02 | 8.3E-02 | -8E-02 | -5E-03 | 5.9E-02 | -5.4E-02 | 2.7E-02 | -9E-03 | 2E-03 | 0 | 0 | 0 | 0 |
| 13 | -1.07 | -2.7E-02 | -1.48E-01 | 2.7E-01 | -2.62E-01 | 1.65E-01 | -7.4E-02 | 2.4E-02 | -6E-03 | 1E-03 | 0 | 0 | 0 | 0 | 0 |
| 14 | 1.735 | -3.9E-02 | -4.3E-02 | 6E-02 | -4.2E-02 | 1.9E-02 | -6E-03 | 2E-03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | -1.013 | -4.4E-02 | -1E-03 | 1.3E-02 | -1.2E-02 | 6E-03 | -2E-03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 7.371 | 4.4E-02 | -2.2E-02 | 1E-02 | -6E-03 | 3E-03 | -1E-03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | 9.061 | -7.1E-02 | 1.2E-02 | 4E-03 | -2E-03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 18 | -0.892 | -7.9E-02 | 2E-02 | -3E-03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.681 | mm | 0.0227 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The aspheric terms are printed with three decimals, although some rise to 70. Rays outside the
  inner half of the aperture cannot be traced with them.
