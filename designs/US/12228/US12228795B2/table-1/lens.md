# Miniature camera lens, 7 elements, 5.05 mm, f/1.93

- lens: US12228795B2/table-1
- source: US12228795B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.05
- f_number: 1.93
- half_field_deg: 44.15
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.05 mm at f/1.93, with a
half field of 44.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9113 | 0.718 | 1.546 / 56 | element 1, asphere |
| 2 | 6.5617 | 0.06 | air | asphere |
| 3 | 6.0575 | 0.22 | 1.689 / 18.2 | element 2, asphere |
| 4 | 3.8485 | 0.235 | air | asphere |
| 5 | 20.2062 | 0.307 | 1.537 / 55.7 | element 3, asphere |
| 6 | -25.3838 | 0.25 | air | asphere |
| 7 | -35.0542 | 0.273 | 1.679 / 19.2 | element 4, asphere |
| 8 | 80.2463 | 0.373 | air | asphere |
| 9 | 15.0035 | 0.277 | 1.641 / 24 | element 5, asphere |
| 10 | 6.0549 | 0.339 | air | asphere |
| 11 | 7.1176 | 0.723 | 1.57 / 37.4 | element 6, asphere |
| 12 | -3.0458 | 0.533 | air | asphere |
| 13 | -18.9611 | 0.38 | 1.537 / 55.7 | element 7, asphere |
| 14 | 1.8285 | 0.238 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.99 | 3.34E-02 | -1.2E-02 | 9E-02 | -3.36E-01 | 7.45E-01 | -1.07E+00 | 9.91E-01 |
| 2 | -45.9 | -9.76E-03 | 2.01E-02 | -2.02E-01 | 1.04E+00 | -3.05E+00 | 5.78E+00 | -7.51E+00 |
| 3 | 15.3 | -3.72E-02 | 2.36E-02 | -4.22E-02 | 4.11E-01 | -1.6E+00 | 3.66E+00 | -5.63E+00 |
| 4 | 6.97 | -1.5E-02 | -4.15E-02 | 4.8E-01 | -2.6E+00 | 1.01E+01 | -2.94E+01 | 6.38E+01 |
| 5 | -1 | 1.31E-02 | -3.58E-01 | 3.5E+00 | -2.25E+01 | 9.88E+01 | -3.06E+02 | 6.8E+02 |
| 6 | -1 | -3.31E-02 | 7.21E-02 | 5.03E-02 | -2.82E+00 | 1.74E+01 | -5.84E+01 | 1.27E+02 |
| 7 | -1 | -1.21E-01 | 4.93E-01 | -3.25E+00 | 1.4E+01 | -4.11E+01 | 8.42E+01 | -1.22E+02 |
| 8 | 0 | -1.03E-01 | 3.76E-01 | -2.49E+00 | 1.13E+01 | -3.5E+01 | 7.57E+01 | -1.17E+02 |
| 9 | 16.7 | -1.5E-01 | 5.31E-03 | 2.58E-01 | -3.31E-01 | -6.91E-01 | 3.35E+00 | -6.39E+00 |
| 10 | 0 | -1.81E-01 | 8.99E-02 | -4.1E-02 | 3.12E-02 | -4.14E-02 | 4.02E-02 | -2.48E-02 |
| 11 | 6.59 | 7.36E-03 | -5.25E-02 | 6.14E-02 | -6.09E-02 | 4.05E-02 | -1.82E-02 | 5.42E-03 |
| 12 | -13.7 | 4.38E-02 | -3.62E-02 | 5.19E-02 | -5.53E-02 | 3.48E-02 | -1.41E-02 | 3.91E-03 |
| 13 | 17.2 | -1.56E-01 | 9.81E-02 | -4.54E-02 | 1.49E-02 | -3.33E-03 | 5.1E-04 | -5.42E-05 |
| 14 | -8.53 | -1.02E-01 | 6.79E-02 | -3.76E-02 | 1.56E-02 | -4.8E-03 | 1.09E-03 | -1.8E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -5.46E-01 | 1.04E-01 | 8.18E-02 | -7.33E-02 | 2.68E-02 | -4.96E-03 | 3.81E-04 |
| 2 | 6.88E+00 | -4.5E+00 | 2.09E+00 | -6.68E-01 | 1.41E-01 | -1.75E-02 | 9.78E-04 |
| 3 | 6.13E+00 | -4.81E+00 | 2.71E+00 | -1.07E+00 | 2.8E-01 | -4.33E-02 | 2.99E-03 |
| 4 | -1.03E+02 | 1.21E+02 | -1.03E+02 | 6.07E+01 | -2.35E+01 | 5.37E+00 | -5.46E-01 |
| 5 | -1.09E+03 | 1.27E+03 | -1.05E+03 | 6.05E+02 | -2.3E+02 | 5.19E+01 | -5.26E+00 |
| 6 | -1.9E+02 | 1.98E+02 | -1.45E+02 | 7.29E+01 | -2.38E+01 | 4.57E+00 | -3.89E-01 |
| 7 | 1.27E+02 | -9.45E+01 | 4.95E+01 | -1.78E+01 | 4.14E+00 | -5.64E-01 | 3.4E-02 |
| 8 | 1.3E+02 | -1.04E+02 | 5.98E+01 | -2.4E+01 | 6.34E+00 | -9.95E-01 | 7E-02 |
| 9 | 7.43E+00 | -5.78E+00 | 3.07E+00 | -1.1E+00 | 2.55E-01 | -3.45E-02 | 2.07E-03 |
| 10 | 1.02E-02 | -2.88E-03 | 5.69E-04 | -7.7E-05 | 6.8E-06 | -3.53E-07 | 8.16E-09 |
| 11 | -1.04E-03 | 1.23E-04 | -8.1E-06 | 2.28E-07 | 0 | 0 | 0 |
| 12 | -7.52E-04 | 1.01E-04 | -9.5E-06 | 6.05E-07 | -2.5E-08 | 6.02E-10 | -6.42E-12 |
| 13 | 3.95E-06 | -1.91E-07 | 5.5E-09 | -5.51E-11 | -1.75E-12 | 6.29E-14 | -6.05E-16 |
| 14 | 2.19E-05 | -1.93E-06 | 1.22E-07 | -5.32E-09 | 1.54E-10 | -2.62E-12 | 2E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.6808 | mm | 0.0374 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.9625 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.9946 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -35.902 | mm | 0.287 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.0293 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.8366 | mm | 0.0307 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.085 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.15 deg | 5.11 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, back focus.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. The
  aspheric terms are printed with few digits, and rounding alone can cause this.
- Index: the patent does not say for which light it is. 5 of the 7 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
