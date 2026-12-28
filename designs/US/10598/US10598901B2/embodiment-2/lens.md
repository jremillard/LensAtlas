# Miniature camera lens, 6 elements, 4.03 mm, f/2.2

- lens: US10598901B2/embodiment-2
- source: US10598901B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.2
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.03 mm at f/2.2, with a half field of 43.9
degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.098 | 0.411 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 10.863 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.645 | 0.24 | 1.8467 / 23.78 | 3 in the patent, element 2, asphere |
| 5 | 3.432 | 0.393 | air | 4 in the patent, asphere |
| 6 | -3.901 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -12.976 | 0.058 | air | 6 in the patent, asphere |
| 8 | 7.644 | 0.493 | 1.7292 / 54.68 | 7 in the patent, element 4, asphere |
| 9 | -11.585 | 0.776 | air | 8 in the patent, asphere |
| 10 | 13.166 | 0.599 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.221 | 0.816 | air | 10 in the patent, asphere |
| 12 | -1.62 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.774 | 0.129 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14827 | 1.4382E-02 | 7.799E-03 | -1.2713E-02 | 1.8779E-02 | -4.6716E-03 | -2.7182E-03 | 3.9225E-03 |
| 3 | -48.912 | 9.4481E-03 | -9.2437E-04 | 2.0395E-02 | 7.1034E-04 | -1.2381E-02 | 9.8564E-03 | 8.088E-03 |
| 4 | -16.785 | -2.8813E-02 | -4.449E-03 | 1.4344E-02 | 1.0036E-02 | -8.9955E-04 | -2.1572E-03 | 1.704E-03 |
| 5 | 0.58281 | -6.2548E-02 | -1.0347E-02 | -4.8012E-04 | 3.5313E-03 | 2.3439E-03 | 5.9397E-03 | -9.971E-03 |
| 6 | 9.6717 | -1.4807E-02 | -2.0872E-02 | -2.2488E-02 | 4.2565E-03 | -1.0194E-02 | -1.3117E-02 | 1.7262E-02 |
| 7 | 61.067 | -3.6787E-02 | 4.3872E-02 | 1.513E-02 | -2.0807E-02 | 1.39E-03 | -2.5545E-03 | 2.8939E-03 |
| 8 | 2.9186 | -9.5412E-02 | 5.2508E-02 | -2.1605E-03 | -2.5396E-03 | -1.0382E-04 | -2.3448E-04 | 3.088E-04 |
| 9 | -9.4849 | -6.876E-02 | -2.0282E-03 | -7.6822E-04 | 3.4055E-03 | -3.2699E-04 | 1.5853E-04 | 1.8734E-04 |
| 10 | 44.475 | -2.5175E-02 | 3.559E-03 | -3.7675E-03 | 2.4054E-04 | -2.8279E-05 | -7.8886E-07 | 2.6256E-06 |
| 11 | -0.36657 | 3.1758E-02 | 4.8289E-03 | -1.8872E-03 | 2.6978E-04 | -3.1023E-06 | -3.6846E-07 | -2.1482E-07 |
| 12 | -3.0133 | -3.987E-02 | 8.2725E-03 | 1.3649E-04 | -6.6315E-05 | -7.313E-06 | 1.3242E-06 | -4.5074E-08 |
| 13 | 3.6248 | -3.0727E-02 | 3.37E-03 | -2.7243E-04 | 4.7025E-06 | -4.3534E-06 | 8.0863E-07 | -4.2536E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.9 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
