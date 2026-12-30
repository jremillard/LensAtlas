# Miniature camera lens, 7 elements, 5.05 mm, f/1.93

- lens: US12228795B2/table-5
- source: US12228795B2
- example: Table 5, TABLE-US-00005 in text.md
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
| 1 | 1.9099 | 0.682 | 1.546 / 56 | element 1, asphere |
| 2 | 6.98 | 0.089 | air | asphere |
| 3 | 6.1887 | 0.2 | 1.679 / 19.2 | element 2, asphere |
| 4 | 3.715 | 0.257 | air | asphere |
| 5 | 20.2062 | 0.319 | 1.537 / 55.7 | element 3, asphere |
| 6 | -21.9351 | 0.299 | air | asphere |
| 7 | -24.8862 | 0.246 | 1.679 / 19.2 | element 4, asphere |
| 8 | 38.0041 | 0.372 | air | asphere |
| 9 | 5.0941 | 0.24 | 1.641 / 24 | element 5, asphere |
| 10 | 3.6229 | 0.354 | air | asphere |
| 11 | 7.1297 | 0.747 | 1.57 / 37.4 | element 6, asphere |
| 12 | -2.9 | 0.534 | air | asphere |
| 13 | -16.8606 | 0.38 | 1.537 / 55.7 | element 7, asphere |
| 14 | 1.7878 | 0.225 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.09 | 2.53E-02 | 8.4E-02 | -4.42E-01 | 1.5E+00 | -3.49E+00 | 5.76E+00 | -6.94E+00 |
| 2 | -52.6 | -2.23E-02 | 1.3E-01 | -7.06E-01 | 2.53E+00 | -6.09E+00 | 1.02E+01 | -1.22E+01 |
| 3 | 16 | -4.46E-02 | -2.93E-02 | 7.89E-01 | -4.72E+00 | 1.73E+01 | -4.22E+01 | 7.14E+01 |
| 4 | 6.77 | -4.44E-02 | 1.68E-01 | -5.4E-01 | -7.18E-01 | 1.64E+01 | -7.86E+01 | 2.13E+02 |
| 5 | -1 | -9.6E-03 | -1.35E-02 | -1.67E-01 | 2.01E+00 | -1.06E+01 | 3.56E+01 | -8.3E+01 |
| 6 | -1 | -8.12E-03 | -2.74E-01 | 2.76E+00 | -1.71E+01 | 7.08E+01 | -2.06E+02 | 4.33E+02 |
| 7 | -1 | -8.6E-02 | -1.3E-01 | 1.72E+00 | -1.09E+01 | 4.21E+01 | -1.09E+02 | 1.99E+02 |
| 8 | 0 | -1.12E-01 | 2.22E-01 | -1.18E+00 | 5.31E+00 | -1.73E+01 | 3.93E+01 | -6.35E+01 |
| 9 | -35.2 | -1.77E-01 | 9.42E-02 | 3.25E-02 | -6.85E-02 | -3.24E-01 | 1.22E+00 | -2.11E+00 |
| 10 | 0 | -2.29E-01 | 1.15E-01 | -3.69E-03 | -1.02E-01 | 1.27E-01 | -7.42E-02 | 1.6E-02 |
| 11 | 6.36 | -2.73E-03 | -4.52E-02 | 6.47E-02 | -6.5E-02 | 4.14E-02 | -1.76E-02 | 4.97E-03 |
| 12 | -14.5 | 1.08E-02 | -1.52E-02 | 3.88E-02 | -3.72E-02 | 1.92E-02 | -6.38E-03 | 1.46E-03 |
| 13 | 14.7 | -1.95E-01 | 1.25E-01 | -5.34E-02 | 1.66E-02 | -3.78E-03 | 6.34E-04 | -7.89E-05 |
| 14 | -8.68 | -1.16E-01 | 7.73E-02 | -3.98E-02 | 1.53E-02 | -4.36E-03 | 9.22E-04 | -1.44E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 6.18E+00 | -4.07E+00 | 1.95E+00 | -6.66E-01 | 1.52E-01 | -2.08E-02 | 1.29E-03 |
| 2 | 1.05E+01 | -6.57E+00 | 2.94E+00 | -9.23E-01 | 1.92E-01 | -2.39E-02 | 1.34E-03 |
| 3 | -8.5E+01 | 7.17E+01 | -4.25E+01 | 1.73E+01 | -4.61E+00 | 7.21E-01 | -5.03E-02 |
| 4 | -3.76E+02 | 4.53E+02 | -3.76E+02 | 2.12E+02 | -7.77E+01 | 1.67E+01 | -1.59E+00 |
| 5 | 1.4E+02 | -1.7E+02 | 1.48E+02 | -9E+01 | 3.62E+01 | -8.62E+00 | 9.21E-01 |
| 6 | -6.65E+02 | 7.45E+02 | -6.02E+02 | 3.41E+02 | -1.28E+02 | 2.88E+01 | -2.91E+00 |
| 7 | -2.56E+02 | 2.36E+02 | -1.53E+02 | 6.87E+01 | -2.01E+01 | 3.45E+00 | -2.64E-01 |
| 8 | 7.34E+01 | -6.08E+01 | 3.58E+01 | -1.46E+01 | 3.91E+00 | -6.19E-01 | 4.37E-02 |
| 9 | 2.31E+00 | -1.73E+00 | 8.96E-01 | -3.18E-01 | 7.36E-02 | -1E-02 | 6.03E-04 |
| 10 | 6.64E-03 | -6.14E-03 | 2.15E-03 | -4.3E-04 | 5.1E-05 | -3.37E-06 | 9.54E-08 |
| 11 | -9.05E-04 | 1.02E-04 | -6.39E-06 | 1.72E-07 | 0 | 0 | 0 |
| 12 | -2.36E-04 | 2.7E-05 | -2.18E-06 | 1.2E-07 | -4.3E-09 | 9.01E-11 | -8.36E-13 |
| 13 | 7.34E-06 | -5.1E-07 | 2.61E-08 | -9.65E-10 | 2.44E-11 | -3.78E-13 | 2.72E-15 |
| 14 | 1.64E-05 | -1.38E-06 | 8.34E-08 | -3.55E-09 | 1E-10 | -1.69E-12 | 1.29E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.5943 | mm | 0.0368 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.1533 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.6326 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.1166 | mm | 0.177 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.8986 | mm | 0.167 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.7124 | mm | 0.0297 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.9881 | mm | 0.0239 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.15 deg | 5.11 | mm | 0.102 | printed | TABLE-US-00005 or the text next to it |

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
- Index: the patent does not say for which light it is. 5 of the 6 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
