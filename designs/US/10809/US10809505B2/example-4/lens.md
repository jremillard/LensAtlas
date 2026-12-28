# Zoom lens, 8 elements, 3.43 to 12.01 mm, f/2.02 to 3.32

- lens: US10809505B2/example-4
- source: US10809505B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 12.01
- f_number: 2.02 to 3.32
- half_field_deg: 67.64 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.43 to 12.01 mm at f/2.02 to
3.32, with a half field of 67.64 to 17.64 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.43 | 2.02 | 67.645 | 22.16 | 2.4 | 3.8 |
| 2 | 6.42 | 2.5 | 33.335 | 9.1 | 5.59 | 4.42 |
| 3 | 12.01 | 3.32 | 17.645 | 1.66 | 12.89 | 3.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.21 | 1.2 | 1.883 / 40.76 | element 1 |
| 2 | 9.749 | 6.76 | air |  |
| 3 | -27.638 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 12.398 | 2 | air |  |
| 5 | 16.137 | 3 | 1.92286 / 18.9 | element 3 |
| 6 | 41.45 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.128 | 3.56 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -69.1 | 0.63 | air | asphere |
| 10 | 32.311 | 0.8 | 1.90366 / 31.32 | element 5 |
| 11 | 5.463 | 3.62 | 1.497 / 81.61 | element 6 |
| 12 | -12.006 | d12 | air |  |
| 13 | 10.924 | 0.8 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 5.518 | d14 | air | asphere |
| 15 | 9.201 | 1.39 | 1.53071 / 55.69 | element 8, asphere |
| 16 | 39.826 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | -1.02723E-04 | -9.19949E-08 |
| 9 | 0 | 2.76596E-04 | -2.31887E-08 |
| 13 | 0 | -3.31698E-03 | 9.95905E-05 |
| 14 | 0 | -4.38301E-03 | 8.45256E-05 |
| 15 | 0 | 1.64846E-03 | -2.56048E-05 |
| 16 | 0 | 2.87943E-03 | -6.70306E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 67.645 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 12.01 | mm | 0.048 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
