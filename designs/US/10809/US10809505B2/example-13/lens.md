# Zoom lens, 9 elements, 3.43 to 15.43 mm, f/2.25 to 4.25

- lens: US10809505B2/example-13
- source: US10809505B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 15.43
- f_number: 2.25 to 4.25
- half_field_deg: 75.44 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 3.43 to 15.43 mm at f/2.25 to
4.25, with a half field of 75.44 to 13.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.43 | 2.25 | 75.445 | 26.52 | 2.4 | 3.8 |
| 2 | 7.35 | 3.14 | 29.865 | 11.48 | 3.74 | 8.4 |
| 3 | 15.43 | 4.25 | 13.9 | 1.5 | 11.69 | 7.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.695 | 1.2 | 1.883 / 40.76 | element 1 |
| 2 | 10.937 | 6.07 | air |  |
| 3 | -25.633 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 13.233 | 2 | air |  |
| 5 | 21.989 | 3 | 1.92286 / 18.9 | element 3 |
| 6 | 111.962 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.61 | 2.06 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -718.906 | 0.5 | air | asphere |
| 10 | 50 | 1.23 | 1.762 / 40.1 | element 5 |
| 11 | -40.515 | 0.5 | air |  |
| 12 | 95.054 | 0.8 | 1.90366 / 31.32 | element 6 |
| 13 | 5.527 | 3.71 | 1.497 / 81.61 | element 7 |
| 14 | -12.217 | d14 | air |  |
| 15 | -53.02 | 0.8 | 1.53071 / 55.69 | element 8, asphere |
| 16 | 10.247 | d16 | air | asphere |
| 17 | -51.479 | 1.91 | 1.53071 / 55.69 | element 9, asphere |
| 18 | -8.306 | 1.5 | air | asphere |
| 19 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | -6.97907E-05 | 5.82419E-07 |
| 9 | 0 | 2.51575E-04 | 8.13644E-07 |
| 15 | 0 | -5.10191E-04 | 1.93625E-05 |
| 16 | 0 | -2.47563E-04 | 2.06916E-05 |
| 17 | 0 | 1.4497E-04 | 2.8655E-05 |
| 18 | 0 | 8.43482E-04 | 2.88486E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 75.445 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 7.35 | mm | 0.0294 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 15.43 | mm | 0.0617 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
