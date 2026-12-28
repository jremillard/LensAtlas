# Miniature camera lens, 6 elements, 7.504 mm, f/1.88

- lens: US9411130B2/embodiment-5
- source: US9411130B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.504
- f_number: 1.88
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.504 mm at
f/1.88, with a half field of 33.29 degrees.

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
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.398 | 1.26 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -24.515 | 0.1 | air | asphere |
| 3 | infinity | 0.135 | air | stop |
| 4 | 4.927 | 0.6 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 2.475 | 0.816 | air | asphere |
| 6 | -98.855 | 0.88 | 1.53113 / 55.75 | element 3, asphere |
| 7 | -18.588 | 0.15 | air | asphere |
| 8 | 10.78 | 0.63 | 1.65055 / 21.53 | element 4, asphere |
| 9 | 11.46 | 0.464 | air | asphere |
| 10 | -11.723 | 1 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -3.053 | 0.15 | air | asphere |
| 12 | 8.268 | 1.12 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 2.427 | 0.67 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.256E-04 | -8.649E-05 | 3.22E-05 | -3.001E-06 | 0 |
| 2 | 0 | 2.341E-03 | 9.344E-04 | -3.183E-04 | 3.061E-05 | 0 |
| 4 | 0 | -1.829E-02 | 4.958E-03 | -1.063E-03 | 8.783E-05 | 0 |
| 5 | 0 | -2.741E-02 | 5.649E-03 | -1.187E-03 | 1.075E-04 | 0 |
| 6 | 0 | -5.129E-03 | -3.758E-04 | 4.468E-05 | 9.191E-05 | 0 |
| 7 | 0 | -2.051E-02 | 1.16E-03 | 2.48E-05 | 6.134E-05 | 0 |
| 8 | 0 | -2.352E-02 | 3.7E-04 | 5.309E-04 | -5.273E-05 | 0 |
| 9 | 0 | -2.057E-02 | 1.136E-03 | 1.409E-04 | -1.441E-05 | 0 |
| 10 | 0 | -1.1E-02 | 1.633E-03 | -5.138E-05 | -7.724E-07 | 0 |
| 11 | -6.384 | -7.934E-03 | 2.72E-03 | -2.21E-04 | 5.83E-06 | 0 |
| 12 | -12.19 | -1.848E-02 | 2.102E-03 | -9.82E-05 | 1.667E-06 | 0 |
| 13 | -5.346 | -1.213E-02 | 1.124E-03 | -8.094E-05 | 2.996E-06 | -4.82E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.504 | mm | 0.03 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
