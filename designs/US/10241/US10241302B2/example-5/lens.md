# Miniature camera lens, 6 elements, 5.49 mm, f/2.17

- lens: US10241302B2/example-5
- source: US10241302B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.49
- f_number: 2.17
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.49 mm at f/2.17, with a half field of 32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.287 | 0.519 | 1.5348 / 55.7 | element 1, asphere |
| 2 | 27.158 | 0.038 | air | stop, asphere |
| 3 | 8.632 | 0.779 | 1.5348 / 55.7 | element 2, asphere |
| 4 | 104.9 | 0.046 | air | asphere |
| 5 | 11.69 | 0.247 | 1.6503 / 21.5 | element 3, asphere |
| 6 | 3.415 | 0.642 | air | asphere |
| 7 | -7.379 | 0.542 | 1.6142 / 25.6 | element 4, asphere |
| 8 | -9.343 | 0.503 | air | asphere |
| 9 | 2 | 0.481 | 1.5348 / 55.7 | element 5, asphere |
| 10 | 2.708 | 0.941 | air | asphere |
| 11 | -2.855 | 0.414 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -14.763 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.793E-02 | 7.178E-04 | -8.124E-02 | 1.294E-01 | -1.213E-01 | 5.877E-02 | -1.138E-02 |
| 2 | 0 | -4.139E-02 | 3.907E-03 | -2.79E-02 | 5.134E-02 | -5.109E-02 | 2.425E-02 | -4.553E-03 |
| 3 | 0 | 1.045E-02 | 3.201E-02 | -2.796E-02 | 5.62E-02 | -5.726E-02 | 2.699E-02 | -5.298E-03 |
| 4 | 0 | 7.741E-03 | -5.13E-02 | 1.086E-01 | -1.286E-01 | 7.041E-02 | -2.013E-02 | 2.451E-03 |
| 5 | 0 | -1.031E-01 | 4.931E-02 | -2.892E-02 | 2.893E-02 | -1.453E-02 | 4.166E-03 | -7.346E-04 |
| 6 | 0 | -8.813E-02 | 7.94E-02 | -5.528E-02 | 1.216E-03 | 6.403E-02 | -5.382E-02 | 1.518E-02 |
| 7 | 0 | -5.052E-02 | -1.158E-02 | 2.845E-02 | -6.309E-02 | 4.081E-02 | -1.279E-02 | 2.917E-04 |
| 8 | 0 | -1.237E-01 | 8.648E-02 | -4.983E-02 | 5.278E-03 | 9.637E-03 | -5.935E-03 | 1.153E-03 |
| 9 | 0 | -2.241E-01 | 8.108E-02 | -4.82E-02 | 2.106E-02 | -5.895E-03 | 7.952E-04 | -3.267E-05 |
| 10 | 0 | -1.472E-01 | 2.706E-02 | -5.371E-03 | 4.066E-04 | 1.575E-04 | -2.967E-05 | 8.922E-07 |
| 11 | 0 | -3.244E-02 | 5.627E-03 | 5.941E-04 | -2.23E-06 | -2.509E-05 | 2.29E-06 | -2.102E-08 |
| 12 | 0 | -3.044E-02 | 9.192E-03 | -1.559E-03 | 5.812E-05 | 9.549E-06 | -1.041E-06 | 3.161E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.49 | mm | 0.022 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
