# Zoom lens, 8 elements, 3.43 to 12 mm, f/2.03 to 3.43

- lens: US10809505B2/example-3
- source: US10809505B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 12
- f_number: 2.03 to 3.43
- half_field_deg: 65.51 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 10 aspheric surfaces. The focal length is 3.43 to 12 mm at f/2.03 to
3.43, with a half field of 65.51 to 17.65 degrees. The table gives 3 positions.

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
| 1 | 3.43 | 2.03 | 65.51 | 24.44 | 2.4 | 3.8 |
| 2 | 6.42 | 2.6 | 33.335 | 10.56 | 4.04 | 6.65 |
| 3 | 12 | 3.43 | 17.65 | 1.5 | 11.28 | 5.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.833 | 1.4 | 1.72916 / 54.68 | element 1 |
| 2 | 10 | 5.71 | air |  |
| 3 | -37.476 | 1.6 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 8.7 | 2.55 | air | asphere |
| 5 | 25.907 | 2.74 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -77.885 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.666 | 2.44 | 1.854 / 40.39 | element 4, asphere |
| 9 | 238.702 | 0.98 | air | asphere |
| 10 | 25.11 | 0.85 | 2.001 / 29.13 | element 5 |
| 11 | 4.842 | 3.72 | 1.497 / 81.61 | element 6 |
| 12 | -13.399 | d12 | air |  |
| 13 | 459.996 | 0.85 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 13.913 | d14 | air | asphere |
| 15 | 12.918 | 1.65 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -71.557 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.21078E-04 | -1.49989E-06 |
| 4 | -1.505 | 3.64113E-04 | -4.31785E-06 |
| 5 | 0 | 1.44294E-04 | -2.58598E-06 |
| 6 | 0 | 1.44117E-05 | -1.92182E-06 |
| 8 | 0 | -7.74716E-05 | -1.84248E-07 |
| 9 | 0 | 1.84935E-04 | 1.05261E-07 |
| 13 | 0 | -5.44665E-04 | 2.08158E-05 |
| 14 | 0 | -3.75204E-04 | 1.15393E-05 |
| 15 | 0 | 1.32007E-03 | 2.07288E-05 |
| 16 | 0 | 2.10795E-03 | 4.52739E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.51 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 12 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
