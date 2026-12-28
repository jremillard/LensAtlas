# Zoom lens, 8 elements, 3.75 to 11.25 mm, f/2.86 to 4.4

- lens: US10809505B2/example-11
- source: US10809505B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 11.25
- f_number: 2.86 to 4.4
- half_field_deg: 55.8 to 18.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.75 to 11.25 mm at f/2.86 to
4.4, with a half field of 55.8 to 18.75 degrees. The table gives 3 positions.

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
| 1 | 3.75 | 2.86 | 55.8 | 25.85 | 2.4 | 3.8 |
| 2 | 6.5 | 3.48 | 32.34 | 12.73 | 3.46 | 5.24 |
| 3 | 11.25 | 4.4 | 18.75 | 4.33 | 5.66 | 6.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.749 | 1.2 | 1.883 / 40.76 | element 1 |
| 2 | 9.39 | 6.66 | air |  |
| 3 | -118.406 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 11.522 | 2 | air |  |
| 5 | 12.335 | 3 | 1.92286 / 18.9 | element 3 |
| 6 | 18.475 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.32 | 2.79 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -102.916 | 0.55 | air | asphere |
| 10 | 78.483 | 0.8 | 1.90366 / 31.32 | element 5 |
| 11 | 6.581 | 2.17 | 1.497 / 81.61 | element 6 |
| 12 | -7.702 | d12 | air |  |
| 13 | 224.796 | 0.8 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 5.4 | d14 | air | asphere |
| 15 | -19.781 | 2.12 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -6.359 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | 4.01494E-06 | 6.73338E-06 |
| 9 | 0 | 8.60759E-04 | 1.07426E-05 |
| 13 | 0 | 4.17582E-04 | -1.79774E-05 |
| 14 | 0 | 6.37043E-04 | 4.44571E-06 |
| 15 | 0 | -1.19565E-03 | 5.07009E-05 |
| 16 | 0 | -4.2756E-05 | 3.1771E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.8 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 6.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 11.25 | mm | 0.045 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
