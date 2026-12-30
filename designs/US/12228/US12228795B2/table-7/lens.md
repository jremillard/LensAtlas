# Miniature camera lens, 7 elements, 5.05 mm, f/1.92

- lens: US12228795B2/table-7
- source: US12228795B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.05
- f_number: 1.92
- half_field_deg: 44
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.05 mm at f/1.92, with a
half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9086 | 0.716 | 1.546 / 56 | element 1, asphere |
| 2 | 6.5538 | 0.06 | air | asphere |
| 3 | 6.0211 | 0.22 | 1.689 / 18.2 | element 2, asphere |
| 4 | 3.8292 | 0.238 | air | asphere |
| 5 | 20.2062 | 0.308 | 1.537 / 55.7 | element 3, asphere |
| 6 | -25.3303 | 0.251 | air | asphere |
| 7 | -35.0542 | 0.272 | 1.679 / 19.2 | element 4, asphere |
| 8 | 84.1481 | 0.375 | air | asphere |
| 9 | 15 | 0.275 | 1.641 / 24 | element 5, asphere |
| 10 | 5.9721 | 0.336 | air | asphere |
| 11 | 7.1084 | 0.73 | 1.57 / 37.4 | element 6, asphere |
| 12 | -3.037 | 0.53 | air | asphere |
| 13 | -18.764 | 0.38 | 1.537 / 55.7 | element 7, asphere |
| 14 | 1.8394 | 0.237 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2 | 3.64E-02 | -4.18E-02 | 2.72E-01 | -1.01E+00 | 2.4E+00 | -3.86E+00 | 4.31E+00 |
| 2 | -46.6 | -1.13E-02 | 3.28E-02 | -2.51E-01 | 1.17E+00 | -3.28E+00 | 6.06E+00 | -7.76E+00 |
| 3 | 15.4 | -3.94E-02 | 2.62E-02 | -5.69E-03 | 1.31E-01 | -5.61E-01 | 1.19E+00 | -1.58E+00 |
| 4 | 7 | -1.7E-02 | -2.95E-02 | 3.69E-01 | -1.8E+00 | 6.11E+00 | -1.57E+01 | 3.11E+01 |
| 5 | -1 | 1.39E-02 | -3.88E-01 | 3.86E+00 | -2.51E+01 | 1.12E+02 | -3.51E+02 | 7.85E+02 |
| 6 | -1 | -3.37E-02 | 9.29E-02 | -2.29E-01 | -9.72E-01 | 1.03E+01 | -4.18E+01 | 1.03E+02 |
| 7 | -1 | -1.21E-01 | 4.93E-01 | -3.25E+00 | 1.4E+01 | -4.11E+01 | 8.42E+01 | -1.22E+02 |
| 8 | 0 | -9.76E-02 | 3.13E-01 | -2.03E+00 | 9.13E+00 | -2.83E+01 | 6.12E+01 | -9.47E+01 |
| 9 | 15.8 | -1.52E-01 | 3.22E-02 | 1.03E-01 | 1.63E-01 | -1.7E+00 | 4.75E+00 | -7.76E+00 |
| 10 | 0 | -1.83E-01 | 9.49E-02 | -6E-02 | 6.92E-02 | -8.67E-02 | 7.52E-02 | -4.31E-02 |
| 11 | 6.6 | 7.28E-03 | -5.25E-02 | 6.12E-02 | -6.07E-02 | 4.04E-02 | -1.82E-02 | 5.45E-03 |
| 12 | -13.7 | 4.29E-02 | -3.36E-02 | 4.92E-02 | -5.35E-02 | 3.38E-02 | -1.38E-02 | 3.81E-03 |
| 13 | 16.6 | -1.57E-01 | 1.02E-01 | -4.99E-02 | 1.72E-02 | -4.02E-03 | 6.48E-04 | -7.34E-05 |
| 14 | -8.71 | -9.8E-02 | 6.25E-02 | -3.31E-02 | 1.32E-02 | -3.97E-03 | 8.96E-04 | -1.5E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -3.38E+00 | 1.85E+00 | -6.81E-01 | 1.58E-01 | -1.94E-02 | 4.73E-04 | 9.68E-05 |
| 2 | 7.06E+00 | -4.6E+00 | 2.13E+00 | -6.83E-01 | 1.45E-01 | -1.81E-02 | 1.02E-03 |
| 3 | 1.44E+00 | -9.36E-01 | 4.46E-01 | -1.54E-01 | 3.66E-02 | -5.24E-03 | 3.3E-04 |
| 4 | -4.77E+01 | 5.54E+01 | -4.73E+01 | 2.84E+01 | -1.12E+01 | 2.63E+00 | -2.73E-01 |
| 5 | -1.27E+03 | 1.48E+03 | -1.23E+03 | 7.09E+02 | -2.7E+02 | 6.1E+01 | -6.17E+00 |
| 6 | -1.71E+02 | 1.98E+02 | -1.59E+02 | 8.8E+01 | -3.19E+01 | 6.8E+00 | -6.48E-01 |
| 7 | 1.27E+02 | -9.45E+01 | 4.95E+01 | -1.78E+01 | 4.14E+00 | -5.64E-01 | 3.4E-02 |
| 8 | 1.06E+02 | -8.58E+01 | 4.98E+01 | -2.01E+01 | 5.37E+00 | -8.51E-01 | 6.04E-02 |
| 9 | 8.42E+00 | -6.29E+00 | 3.26E+00 | -1.15E+00 | 2.64E-01 | -3.55E-02 | 2.12E-03 |
| 10 | 1.69E-02 | -4.62E-03 | 8.84E-04 | -1.16E-04 | 9.99E-06 | -5.06E-07 | 1.14E-08 |
| 11 | -1.05E-03 | 1.24E-04 | -8.2E-06 | 2.31E-07 | 0 | 0 | 0 |
| 12 | -7.34E-04 | 9.89E-05 | -9.27E-06 | 5.91E-07 | -2.44E-08 | 5.89E-10 | -6.29E-12 |
| 13 | 5.89E-06 | -3.33E-07 | 1.3E-08 | -3.32E-10 | 5.08E-12 | -3.8E-14 | 7.14E-17 |
| 14 | 1.85E-05 | -1.66E-06 | 1.06E-07 | -4.72E-09 | 1.38E-10 | -2.39E-12 | 1.84E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.6743 | mm | 0.0374 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.9148 | mm | 0.127 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.9751 | mm | 0.168 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -36.4166 | mm | 0.291 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.6639 | mm | 0.125 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.8283 | mm | 0.0306 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.0987 | mm | 0.0248 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.0 deg | 5.11 | mm | 0.102 | printed | TABLE-US-00007 or the text next to it |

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
