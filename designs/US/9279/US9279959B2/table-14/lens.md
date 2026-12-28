# Miniature camera lens, 6 elements, 4.65 mm, f/2.2

- lens: US9279959B2/table-14
- source: US9279959B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.65 mm at f/2.2, with a half field of
36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.794 | 0.699 | 1.544 / 56.1 | element 1, asphere |
| 2 | -121.24 | 0.04 | air | asphere |
| 3 | infinity | 0 | air | stop in the patent, stop |
| 4 | 4.256 | 0.295 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.918 | 0.273 | air | asphere |
| 6 | 13.299 | 0.28 | 1.64 / 23.3 | element 3, asphere |
| 7 | 9.025 | 0.207 | air | asphere |
| 8 | 39.632 | 0.527 | 1.544 / 56.1 | element 4, asphere |
| 9 | -4.057 | 0.395 | air | asphere |
| 10 | -1.108 | 0.332 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.359 | 0.203 | air | asphere |
| 12 | 2.717 | 1 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.835 | 0.276 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.792 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.53E-03 | 1.12789E-02 | -2.6632E-02 | 2.08755E-02 | -6.557E-03 | -1.211E-03 |
| 2 | 0 | -1.6152E-02 | 7.02148E-02 | -1.12037E-01 | 8.03906E-02 | -2.903E-02 | 2.6039E-03 |
| 4 | -61.19369 | 3.39733E-02 | -1.339E-03 | -1.1758E-02 | 5.1128E-03 | 4.664E-04 | 0 |
| 5 | -1.897025 | -1.9301E-02 | 7.07356E-02 | -3.9424E-02 | 9.6738E-03 | 3.6187E-03 | 0 |
| 6 | 0 | -6.6794E-02 | 7.88343E-02 | -9.9791E-02 | 8.7585E-02 | -2.5764E-02 | -7.01E-04 |
| 7 | 1.6902788 | -9.5432E-02 | 8.40904E-02 | -7.4629E-02 | 5.92147E-02 | -9.667E-03 | 0 |
| 8 | 0 | -9.058E-02 | 2.1316E-02 | -1.762E-02 | 1.8252E-02 | 5.705E-03 | -4.48E-03 |
| 9 | 0 | -1.42E-02 | -2.763E-02 | 2.1958E-02 | -5.42E-03 | 1.585E-03 | -6.1E-04 |
| 10 | -4.8093 | -4.228E-02 | 1.1198E-02 | -7.37E-03 | 1.28E-02 | -7.31E-03 | 8.97E-04 |
| 11 | -4.58461 | -4.457E-02 | 9.496E-03 | 6.389E-03 | -5.1E-04 | -1.07E-03 | 1.95E-04 |
| 12 | -15.86686 | -8.9948E-02 | 1.81961E-02 | -1.95E-04 | -2.72E-04 | 2.1E-05 | 0 |
| 13 | -7.60467 | -3.67E-02 | 5.514E-03 | -6.5E-04 | 2.96E-05 | 1.4E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
