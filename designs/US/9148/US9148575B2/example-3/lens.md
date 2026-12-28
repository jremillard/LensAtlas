# Zoom lens, 8 elements, 2.25 to 9.08 mm, f/1.46 to 2.8

- lens: US9148575B2/example-3
- source: US9148575B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.25 to 9.08
- f_number: 1.46 to 2.8
- half_field_deg: 41.3 to 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 2 aspheric surfaces. The focal length is 2.25 to 9.08 mm
at f/1.46 to 2.8, with a half field of 41.3 to 9.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 2.25 | 1.46 | 41.3 | 13.17 | 0.51 | 1.402926 |
| 2 | 4.78 | 1.94 | 18.9 | 4.37 | 3.17 | 1.404376 |
| 3 | 9.08 | 2.8 | 9.9 | 0.66 | 7.7 | 1.398011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.957 | 0.45 | 1.883 / 40.8 | element 1 |
| 2 | 4.038 | 2.63 | air |  |
| 3 | -9.237 | 0.45 | 1.6779 / 50.7 | element 2 |
| 4 | 27.184 | 0.15 | air |  |
| 5 | 10.952 | 0.93 | 1.95906 / 17.5 | element 3 |
| 6 | 39.88 | d6 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 6.826 | 1.68 | 1.59522 / 67.7 | element 4 |
| 9 | 32.839 | 0.15 | air |  |
| 10 | 5.165 | 2.62 | 1.497 / 81.5 | element 5 |
| 11 | -8.958 | 0.4 | 1.90366 / 31.3 | element 6 |
| 12 | 13.917 | 0.72 | air |  |
| 13 | 6.015 | 2.6 | 1.5311 / 56 | element 7, asphere |
| 14 | -6.094 | 1.6 | air | asphere |
| 15 | -7.324 | 0.5 | 1.69895 / 30.1 | element 8 |
| 16 | -36.247 | d16 | air |  |
| 17 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -3.1572E-03 | -8.90259E-05 | 1.50592E-06 | 4.75512E-07 |
| 14 | 0 | 1.11284E-03 | -9.90132E-05 | 1.07057E-05 | 4.75512E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.25 | mm | 0.009 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.3 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 4.78 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.9 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 9.08 | mm | 0.0363 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.9 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- The focus on the axis is not sharp at position 3 with the printed numbers and F-number. It gets
  sharp with A10 of surface 14 a tenth as large, so that term may be misprinted. The table has it as
  printed.
