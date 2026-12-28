# Zoom lens, 8 elements, 3.43 to 10.29 mm, f/2.86 to 4.18

- lens: US10809505B2/example-9
- source: US10809505B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 10.29
- f_number: 2.86 to 4.18
- half_field_deg: 58.42 to 20.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 3.43 to 10.29 mm at f/2.86 to
4.18, with a half field of 58.42 to 20.36 degrees. The table gives 3 positions.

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
| 1 | 3.43 | 2.86 | 58.42 | 25.08 | 2.42 | 4.05 |
| 2 | 5.95 | 3.5 | 35.18 | 11.6 | 3.67 | 6.87 |
| 3 | 10.29 | 4.18 | 20.36 | 1.5 | 11.27 | 3.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.104 | 1.4 | 1.72916 / 54.68 | element 1 |
| 2 | 11 | 5.22 | air |  |
| 3 | -82.207 | 1.8 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 9 | 2.52 | air | conic |
| 5 | 91.792 | 2.59 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -28.65 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.855 | 1.13 | 1.8061 / 40.92 | element 4, asphere |
| 9 | 59.022 | 2.98 | air | asphere |
| 10 | 18.257 | 0.85 | 1.84666 / 23.78 | element 5 |
| 11 | 6.398 | 2.04 | 1.497 / 81.61 | element 6 |
| 12 | -19.162 | d12 | air |  |
| 13 | 8.713 | 0.85 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 5.4 | d14 | air | asphere |
| 15 | 8.814 | 2.22 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -552.033 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -3.98119E-05 | 2.21344E-07 |
| 4 | -2.514 | 0 | 0 |
| 5 | 0 | 9.08045E-05 | 2.86969E-07 |
| 6 | 0 | 5.84778E-05 | 1.90485E-07 |
| 8 | 0 | -5.38736E-05 | 5.0482E-06 |
| 9 | 0 | 7.00302E-05 | 5.86825E-06 |
| 13 | 0 | -1.52456E-03 | 2.65514E-05 |
| 14 | 0 | -1.7834E-03 | 2.10737E-05 |
| 15 | 0 | 6.59352E-04 | -9.52922E-06 |
| 16 | 0 | 1.81712E-03 | -3.56457E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.42 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 5.95 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 10.29 | mm | 0.0412 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
