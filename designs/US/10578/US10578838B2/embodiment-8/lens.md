# Miniature camera lens, 5 elements, 5.16 mm, f/2.69

- lens: US10578838B2/embodiment-8
- source: US10578838B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.16
- f_number: 2.69
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.16 mm at f/2.69, with a half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.414 | air | stop |
| 2 | 1.391 | 0.575 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.814 | 0.176 | air | asphere |
| 4 | -8.767 | 0.23 | 1.669 / 19.5 | element 2, asphere |
| 5 | 5.752 | 0.223 | air | asphere |
| 6 | infinity | 0.215 | air |  |
| 7 | 9.736 | 0.368 | 1.669 / 19.5 | element 3, asphere |
| 8 | -41.003 | 0.607 | air | asphere |
| 9 | -4.354 | 0.3 | 1.584 / 28.2 | element 4, asphere |
| 10 | -3.637 | 1.101 | air | asphere |
| 11 | -2.304 | 0.32 | 1.534 / 55.9 | element 5, asphere |
| 12 | -209.432 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.69418 | -1.845E-02 | -3.7976E-02 | 2.5565E-02 | -2.3207E-02 | 0 | 0 | 0 |
| 3 | 2.5285 | -6.8816E-03 | 1.7672E-02 | 7.1381E-02 | -2.4794E-02 | 2.1316E-02 | 0 | 0 |
| 4 | 88.514 | 4.2646E-02 | 1.2185E-01 | -2.2423E-02 | 5.8855E-03 | -4.865E-02 | 0 | 0 |
| 5 | -4.5209 | 6.9756E-02 | 1.3342E-01 | 7.5233E-02 | -1.1025E-01 | 0 | 0 | 0 |
| 7 | -98.99 | -1.0462E-01 | -1.0122E-02 | 1.4065E-01 | -2.2459E-01 | 2.7797E-01 | -1.2314E-01 | 0 |
| 8 | -99 | -1.1273E-01 | -1.0312E-01 | 2.6466E-01 | -3.5409E-01 | 2.8123E-01 | -7.8984E-02 | 0 |
| 9 | 0 | 1.0339E-02 | -6.1192E-02 | -1.8102E-01 | 1.4457E-01 | -1.5503E-02 | -4.4445E-03 | 0 |
| 10 | -17.008 | 4.7152E-02 | 2.709E-02 | -2.3195E-01 | 2.4296E-01 | -1.1323E-01 | 2.6129E-02 | -2.4592E-03 |
| 11 | -1.7188 | 4.819E-02 | -3.7334E-03 | -1.3098E-02 | 5.8509E-03 | -1.0176E-03 | 7.8986E-05 | -2.1936E-06 |
| 12 | 0.16216 | -8.1263E-03 | 3.8102E-03 | -5.3817E-03 | 1.8099E-03 | -3.1476E-04 | 2.9492E-05 | -1.1209E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.16 | mm | 0.0206 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.16 | mm | 0.0413 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.8 | mm | 0.0944 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.75 | mm | 0.262 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
