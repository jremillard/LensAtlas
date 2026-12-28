# Miniature camera lens, 7 elements, 7.05 mm, f/2.01

- lens: US10191248B2/example-8
- source: US10191248B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.05
- f_number: 2.01
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.05 mm at f/2.01, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.589 | air | stop |
| 2 | 2.968 | 1 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 100 | 0.049 | air | asphere |
| 4 | 3.187 | 0.28 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.113 | 0.807 | air | asphere |
| 6 | -100 | 0.375 | 1.5438 / 55.57 | element 3, asphere |
| 7 | 119.1 | 0.228 | air | asphere |
| 8 | 7.612 | 0.888 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -104.117 | 0.296 | air | asphere |
| 10 | -2.842 | 0.612 | 1.6391 / 23.25 | element 5, asphere |
| 11 | -3.793 | 0.206 | air | asphere |
| 12 | 4.611 | 1.078 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 12.267 | 0.878 | air | asphere |
| 14 | -67.257 | 0.95 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 4.145 | 0.22 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.655 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.496E-03 | -3.122E-04 | 1.43E-04 | 0 | 0 | 0 | 0 |
| 3 | 0 | 4.159E-03 | 8.039E-04 | -2.641E-04 | 1.007E-05 | 0 | 0 | 0 |
| 4 | 0 | -4.087E-02 | 1.221E-02 | -2.252E-03 | 1.153E-04 | 0 | 0 | 0 |
| 5 | 0 | -5.062E-02 | 1.313E-02 | -2.53E-03 | 1.515E-04 | 0 | 0 | 0 |
| 6 | 0 | 2.376E-05 | -1.758E-03 | 5.585E-04 | -2.178E-05 | 0 | 0 | 0 |
| 7 | 0 | -1.152E-02 | 3.042E-04 | 4.443E-04 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.924E-02 | -6.454E-04 | 3.29E-04 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.775E-02 | 5.957E-04 | -1.14E-04 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.38E-02 | 3.493E-03 | -8.567E-04 | 7.675E-05 | 0 | 0 | 0 |
| 11 | -0.7226 | 1.555E-03 | 2.55E-03 | -5.015E-04 | 4.026E-05 | 0 | 0 | 0 |
| 12 | 0 | -1.257E-02 | 8.64E-04 | -1.058E-03 | 2.893E-04 | -4.093E-05 | 2.179E-06 | 0 |
| 13 | 0 | 8.601E-03 | -4.926E-03 | 9.028E-04 | -1.127E-04 | 8.856E-06 | -3.819E-07 | 6.893E-09 |
| 14 | 0 | -2.701E-02 | 1.101E-03 | 3.866E-04 | -5.222E-05 | 2.677E-06 | -5.824E-08 | 3.689E-10 |
| 15 | -4.489 | -2.291E-02 | 2.499E-03 | -2.222E-04 | 1.387E-05 | -4.794E-07 | 6.643E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.05 | mm | 0.0282 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.5 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
