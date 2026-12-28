# Zoom lens, 20 elements, 72.1 to 291.5 mm, f/4.6 to 6.45

- lens: US11143852B2/embodiment-7
- source: US11143852B2
- example: Embodiment 7, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 291.5
- f_number: 4.6 to 6.45
- half_field_deg: 16.31 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 20
elements and 2 aspheric surfaces. The focal length is 72.1 to 291.5 mm at f/4.6 to 6.45, with a half
field of 16.31 to 4.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.5999 | 16.3124 | 16.5814 | 23.399 | 8.8244 | 20.5 |
| 2 | 149.9999 | 5.0003 | 7.939 | 35.3224 | 10.9912 | 4.5645 | 42.5702 |
| 3 | 291.4997 | 6.4501 | 4.1494 | 49.8583 | 1.5 | 2.6913 | 71.2553 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.4643 | 4.7013 | 1.48749 / 70.24 | element 1 |
| 2 | 1272.3853 | 0.2 | air |  |
| 3 | 112.1625 | 1.2 | 1.70154 / 41.24 | element 2 |
| 4 | 55.6158 | 7.7447 | 1.43875 / 94.94 | element 3 |
| 5 | -539.4425 | d5 | air |  |
| 6 | -247.1969 | 1.2 | 1.7432 / 49.34 | element 4 |
| 7 | 158.9413 | 1.2 | air |  |
| 8 | -175.1592 | 0.8 | 1.7859 / 44.2 | element 5 |
| 9 | 33.2292 | 3.3929 | 1.92286 / 20.88 | element 6 |
| 10 | 93.205 | 2.9489 | air |  |
| 11 | -47.1415 | 1 | 1.48749 / 70.24 | element 7 |
| 12 | 932.8063 | d12 | air |  |
| 13 | 52.7618 | 0.25 | 1.5146 / 49.96 | element 8, asphere |
| 14 | 56.0006 | 4.4355 | 1.883 / 40.8 | element 9 |
| 15 | -143.967 | 0.6191 | air |  |
| 16 | 64.0723 | 7 | 1.51633 / 64.14 | element 10 |
| 17 | -42.9797 | 1 | 1.91082 / 35.25 | element 11 |
| 18 | 177.8962 | d18 | air |  |
| 19 | infinity | 1 | air | stop |
| 20 | 34.9841 | 6 | 1.48749 / 70.24 | element 12 |
| 21 | -205.0838 | 1.2 | 1.92119 / 23.96 | element 13 |
| 22 | 48.87 | 0.2 | air |  |
| 23 | 30.6099 | 5.8 | 1.51633 / 64.14 | element 14 |
| 24 | -300.777 | 13.4699 | air |  |
| 25 | 35.2632 | 0.2 | 1.5146 / 49.96 | element 15, asphere |
| 26 | 35.4682 | 5.7 | 1.738 / 32.33 | element 16 |
| 27 | -20.2725 | 1.2 | 1.83481 / 42.74 | element 17 |
| 28 | 28.1903 | 4.2 | 1.6727 / 32.1 | element 18 |
| 29 | -81.7124 | 1.5384 | air |  |
| 30 | -91.7124 | 1 | 1.8515 / 40.78 | element 19 |
| 31 | 53.603 | 6.8506 | air |  |
| 32 | -17.4556 | 1 | 1.59522 / 67.73 | element 20 |
| 33 | -31.2111 | d33 | air |  |
| 34 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.3909E-07 | 9.32745E-10 | 9.70513E-13 | 4.73081E-17 |
| 25 | 0 | -8.30793E-06 | -1.62953E-09 | -7.69283E-11 | 5.06491E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.3124 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 149.9999 | mm | 0.6 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 291.4997 | mm | 1.17 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
