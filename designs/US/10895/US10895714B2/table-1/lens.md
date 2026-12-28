# Telephoto lens, 16 elements, 392.543 mm, f/2.9

- lens: US10895714B2/table-1
- source: US10895714B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.543
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including the same". It has 16 elements with spherical surfaces only. The focal length is 392.543 mm
at f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.203 | 16.2 | 1.5927 / 35.31 | element 1 |
| 2 | 720.83 | 100 | air |  |
| 3 | 102.935 | 15.03 | 1.43387 / 95.1 | element 2 |
| 4 | -349.019 | 0.25 | air |  |
| 5 | -340.206 | 3 | 1.85478 / 24.8 | element 3 |
| 6 | 82.422 | 3.06 | air |  |
| 7 | 83.827 | 13.05 | 1.43387 / 95.1 | element 4 |
| 8 | -1054.911 | 29.29 | air |  |
| 9 | 69.179 | 6.24 | 1.89286 / 20.36 | element 5 |
| 10 | 130.865 | 5 | air |  |
| 11 | 64.898 | 2.3 | 1.673 / 38.15 | element 6 |
| 12 | 45.435 | 2.03 | air |  |
| 13 | 57.495 | 6.55 | 1.43387 / 95.1 | element 7 |
| 14 | 119.415 | 7.99 | air |  |
| 15 | infinity | 5.05 | air | stop |
| 16 | -5145.427 | 1.87 | 1.91082 / 35.25 | element 8 |
| 17 | 66.104 | 33.29 | air |  |
| 18 | 85.97 | 2.5 | 1.80809 / 22.76 | element 9 |
| 19 | 46.188 | 10.04 | 1.57501 / 41.5 | element 10 |
| 20 | -112.535 | 1.07 | air |  |
| 21 | 179.837 | 4.16 | 1.8061 / 33.27 | element 11 |
| 22 | -94.105 | 1.44 | 1.497 / 81.54 | element 12 |
| 23 | 38.338 | 5.51 | air |  |
| 24 | -73.606 | 1.47 | 1.6968 / 55.53 | element 13 |
| 25 | 75.078 | 4.05 | air |  |
| 26 | 84.929 | 7.29 | 1.67542 / 34.82 | element 14 |
| 27 | -188.548 | 1.58 | air |  |
| 28 | 89.906 | 14.75 | 1.67542 / 34.82 | element 15 |
| 29 | -107.536 | 2 | 1.80518 / 25.46 | element 16 |
| 30 | 6528.688 | 3.03 | air |  |
| 31 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 32 | infinity | 60.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.543 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60.7 | mm | 0.243 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
