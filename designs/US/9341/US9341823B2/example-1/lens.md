# Miniature camera lens, 5 elements, 2.917 mm, f/2.45

- lens: US9341823B2/example-1
- source: US9341823B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.917
- f_number: 2.45
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.917 mm at f/2.45, with a half field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.022 | 0.441 | 1.544 / 55.57 | element 1, asphere |
| 3 | -13.146 | 0.048 | air | asphere |
| 4 | -4.287 | 0.234 | 1.639 / 23.25 | element 2, asphere |
| 5 | 4.858 | 0.284 | air | asphere |
| 6 | 42.666 | 0.267 | 1.535 / 55.66 | element 3, asphere |
| 7 | 18.737 | 0.276 | air | asphere |
| 8 | -2.087 | 0.301 | 1.639 / 23.25 | element 4, asphere |
| 9 | -2.715 | 0.06 | air | asphere |
| 10 | 1.125 | 0.512 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.916 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.17 |  |
| 13 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.06114 | -6.219E-02 | 2.299E-01 | -1.989E+00 | 3.816E+00 | -4.291E+00 | -4.029E+00 | 0 |
| 3 | -41.01 | -7.195E-04 | -1.983E+00 | 1.225E+01 | -4.177E+01 | 6.014E+01 | -2.701E+01 | 0 |
| 4 | -130 | 1.036E-01 | -1.063E+00 | 1.113E+01 | -4.128E+01 | 6.352E+01 | -2.433E+01 | 0 |
| 5 | 44.89 | 2.32E-01 | 7.439E-01 | -2.971E+00 | 1.313E+01 | -3.13E+01 | 3.607E+01 | 0 |
| 6 | -0.1315 | -3.038E-01 | 5.806E-02 | -1.054E+01 | 7.809E+01 | -2.544E+02 | 4.009E+02 | -2.542E+02 |
| 7 | -0.2006 | 2.222E-01 | -2.504E+00 | 3.378E+00 | 5.73E+00 | -2.508E+01 | 3.159E+01 | -1.403E+01 |
| 8 | -19.73 | 1.42E+00 | -5.214E+00 | 1.055E+01 | -1.626E+01 | 1.668E+01 | -1.016E+01 | 2.658E+00 |
| 9 | 1.298 | 8.958E-01 | -2.087E+00 | 2.367E+00 | -1.743E+00 | 7.859E-01 | -1.805E-01 | 1.389E-02 |
| 10 | -3.587 | -6.795E-01 | 4.538E-01 | -1.844E-01 | 9.445E-02 | -4.499E-02 | 1.159E-02 | -1.158E-03 |
| 11 | -5.022 | -3.469E-01 | 2.757E-01 | -2E-01 | 1.111E-01 | -4.075E-02 | 8.258E-03 | -6.788E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.917 | mm | 0.0117 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
