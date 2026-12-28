# Zoom lens, 7 elements, 12.62 to 36.34 mm, f/3.69 to 6.62

- lens: US9602733B2/example-2
- source: US9602733B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 36.34
- f_number: 3.69 to 6.62
- half_field_deg: 45.38 to 16.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 5 aspheric surfaces. The focal length
is 12.62 to 36.34 mm at f/3.69 to 6.62, with a half field of 45.38 to 16.75 degrees. The table gives
3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 12.62 | 3.69 | 45.38 | 18.62 | 1.5 | 4.95 |
| 2 | 21.42 | 4.77 | 27.485 | 7.1 | 3.81 | 9.73 |
| 3 | 36.34 | 6.62 | 16.745 | 0.3 | 6.94 | 17.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4899.806 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 10.31 | 4.63 | air | asphere |
| 3 | 20.824 | 2.51 | 1.92286 / 18.9 | element 2 |
| 4 | 43.256 | d4 | air |  |
| 5 | 12.18 | 2.54 | 1.7432 / 49.34 | element 3, asphere |
| 6 | 101.992 | 1.5 | air | asphere |
| 7 | infinity | 1.75 | air | stop |
| 8 | 17.847 | 0.8 | 1.80518 / 25.42 | element 4 |
| 9 | 6.608 | 2.8 | 1.51823 / 58.9 | element 5 |
| 10 | -24.116 | d10 | air |  |
| 11 | 67.284 | 0.8 | 1.497 / 81.61 | element 6, asphere |
| 12 | 10.693 | d12 | air | asphere |
| 13 | -33.128 | 2.6 | 1.72916 / 54.68 | element 7 |
| 14 | -20 | 12.34 | air |  |
| 15 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.997 | 3.21631E-05 | 0 |
| 5 | 0 | 4.30614E-08 | -5.15774E-08 |
| 6 | 0 | 8.0172E-05 | -1.23753E-07 |
| 11 | 0 | -2.68957E-05 | -5.90843E-06 |
| 12 | 0 | 4.70207E-05 | -7.57755E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.38 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.42 | mm | 0.0857 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 36.34 | mm | 0.145 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
