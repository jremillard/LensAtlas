# Miniature camera lens, 7 elements, 5.05 mm, f/1.92

- lens: US12228795B2/table-3
- source: US12228795B2
- example: Table 3, TABLE-US-00003 in text.md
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
| 1 | 1.909 | 0.718 | 1.546 / 56 | element 1, asphere |
| 2 | 6.5707 | 0.061 | air | asphere |
| 3 | 6.0017 | 0.22 | 1.689 / 18.2 | element 2, asphere |
| 4 | 3.8216 | 0.239 | air | asphere |
| 5 | 20.2062 | 0.307 | 1.537 / 55.7 | element 3, asphere |
| 6 | -25.9245 | 0.249 | air | asphere |
| 7 | -35.0542 | 0.271 | 1.679 / 19.2 | element 4, asphere |
| 8 | 87.4355 | 0.378 | air | asphere |
| 9 | 15 | 0.274 | 1.641 / 24 | element 5, asphere |
| 10 | 5.9264 | 0.334 | air | asphere |
| 11 | 7.1068 | 0.729 | 1.57 / 37.4 | element 6, asphere |
| 12 | -3.0279 | 0.531 | air | asphere |
| 13 | -18.5005 | 0.38 | 1.537 / 55.7 | element 7, asphere |
| 14 | 1.846 | 0.237 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.99 | 3.29E-02 | -5.61E-03 | 4.38E-02 | -1.06E-01 | -2.49E-02 | 6.8E-01 | -1.75E+00 |
| 2 | -46.4 | -1.41E-02 | 5.21E-02 | -3.45E-01 | 1.47E+00 | -3.93E+00 | 7.06E+00 | -8.84E+00 |
| 3 | 15.4 | -4E-02 | 3.19E-02 | -3.85E-02 | 2.68E-01 | -9.47E-01 | 1.95E+00 | -2.63E+00 |
| 4 | 7 | -1.82E-02 | -4.39E-03 | 9.74E-02 | 6.2E-02 | -2.3E+00 | 1.05E+01 | -2.63E+01 |
| 5 | -1 | 1.21E-02 | -3.71E-01 | 3.71E+00 | -2.41E+01 | 1.07E+02 | -3.31E+02 | 7.36E+02 |
| 6 | -1 | -3.27E-02 | 9.19E-02 | -3.71E-01 | 5.32E-01 | 2.13E+00 | -1.37E+01 | 3.73E+01 |
| 7 | -1 | -1.21E-01 | 4.93E-01 | -3.25E+00 | 1.4E+01 | -4.11E+01 | 8.42E+01 | -1.22E+02 |
| 8 | 0 | -1.01E-01 | 3.43E-01 | -2.15E+00 | 9.38E+00 | -2.84E+01 | 6.06E+01 | -9.28E+01 |
| 9 | 11.9 | -1.55E-01 | 4.35E-02 | 8.48E-02 | 1.34E-01 | -1.52E+00 | 4.37E+00 | -7.3E+00 |
| 10 | 0 | -1.85E-01 | 1.05E-01 | -8.72E-02 | 1.09E-01 | -1.24E-01 | 9.87E-02 | -5.37E-02 |
| 11 | 6.6 | 7.14E-03 | -5.15E-02 | 5.95E-02 | -5.97E-02 | 4.03E-02 | -1.83E-02 | 5.51E-03 |
| 12 | -13.7 | 4.2E-02 | -3.28E-02 | 4.87E-02 | -5.4E-02 | 3.47E-02 | -1.43E-02 | 4.02E-03 |
| 13 | 16.3 | -1.57E-01 | 1.03E-01 | -5.12E-02 | 1.81E-02 | -4.33E-03 | 7.2E-04 | -8.48E-05 |
| 14 | -8.83 | -9.84E-02 | 6.41E-02 | -3.5E-02 | 1.43E-02 | -4.4E-03 | 1E-03 | -1.69E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 2.47E+00 | -2.25E+00 | 1.37E+00 | -5.58E-01 | 1.46E-01 | -2.23E-02 | 1.5E-03 |
| 2 | 7.91E+00 | -5.08E+00 | 2.32E+00 | -7.37E-01 | 1.54E-01 | -1.91E-02 | 1.06E-03 |
| 3 | 2.48E+00 | -1.67E+00 | 8.16E-01 | -2.82E-01 | 6.57E-02 | -9.14E-03 | 5.66E-04 |
| 4 | 4.23E+01 | -4.59E+01 | 3.38E+01 | -1.66E+01 | 5.21E+00 | -9.31E-01 | 7.17E-02 |
| 5 | -1.18E+03 | 1.37E+03 | -1.13E+03 | 6.52E+02 | -2.48E+02 | 5.58E+01 | -5.64E+00 |
| 6 | -6.31E+01 | 7.22E+01 | -5.7E+01 | 3.09E+01 | -1.1E+01 | 2.35E+00 | -2.29E-01 |
| 7 | 1.27E+02 | -9.45E+01 | 4.95E+01 | -1.78E+01 | 4.14E+00 | -5.64E-01 | 3.4E-02 |
| 8 | 1.03E+02 | -8.28E+01 | 4.77E+01 | -1.92E+01 | 5.1E+00 | -8.04E-01 | 5.69E-02 |
| 9 | 8.04E+00 | -6.08E+00 | 3.17E+00 | -1.13E+00 | 2.6E-01 | -3.51E-02 | 2.1E-03 |
| 10 | 2.03E-02 | -5.43E-03 | 1.03E-03 | -1.34E-04 | 1.14E-05 | -5.77E-07 | 1.3E-08 |
| 11 | -1.06E-03 | 1.26E-04 | -8.34E-06 | 2.35E-07 | 0 | 0 | 0 |
| 12 | -7.84E-04 | 1.07E-04 | -1.01E-05 | 6.53E-07 | -2.72E-08 | 6.63E-10 | -7.16E-12 |
| 13 | 7.15E-06 | -4.32E-07 | 1.85E-08 | -5.44E-10 | 1.05E-11 | -1.2E-13 | 6.31E-16 |
| 14 | 2.07E-05 | -1.85E-06 | 1.18E-07 | -5.21E-09 | 1.52E-10 | -2.61E-12 | 2.01E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.671 | mm | 0.0374 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.9213 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.1899 | mm | 0.17 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -36.8248 | mm | 0.295 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.4644 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.8201 | mm | 0.0306 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.1046 | mm | 0.0248 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.0 deg | 5.11 | mm | 0.102 | printed | TABLE-US-00003 or the text next to it |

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
