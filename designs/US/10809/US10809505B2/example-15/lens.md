# Zoom lens, 8 elements, 3.43 to 10.29 mm, f/2.99 to 4.79

- lens: US10809505B2/example-15
- source: US10809505B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 10.29
- f_number: 2.99 to 4.79
- half_field_deg: 64.56 to 20.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 7 aspheric surfaces. The focal length is 3.43 to 10.29 mm at f/2.99 to
4.79, with a half field of 64.56 to 20.36 degrees. The table gives 3 positions.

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
| 1 | 3.43 | 2.99 | 64.555 | 20.76 | 2.4 | 3.8 |
| 2 | 5.94 | 3.6 | 35.395 | 9.53 | 3.11 | 6.26 |
| 3 | 10.29 | 4.79 | 20.36 | 3.59 | 3.77 | 11.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.065 | 1.2 | 1.72916 / 54.68 | element 1 |
| 2 | 10.081 | 7.38 | air |  |
| 3 | -41.358 | 1 | 1.64 / 60.08 | element 2 |
| 4 | 9.717 | 2.05 | air |  |
| 5 | 11.199 | 3 | 1.92286 / 18.9 | element 3 |
| 6 | 16.774 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.438 | 5.03 | 1.497 / 81.61 | element 4, asphere |
| 9 | -7.411 | 0.8 | 1.90366 / 31.32 | element 5 |
| 10 | 196.66 | 0.5 | air |  |
| 11 | 10.004 | 1.67 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -10.77 | d12 | air | asphere |
| 13 | -21.947 | 0.8 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 5.403 | d14 | air | asphere |
| 15 | 71.97 | 2.76 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -6.898 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.62745E-05 | -2.50727E-06 | 2.372E-07 |
| 11 | 0 | -5.05801E-04 | 1.02059E-05 | 0 |
| 12 | 0 | 3.95717E-04 | 7.87815E-06 | 0 |
| 13 | 0 | 5.42881E-04 | -2.7497E-05 | 0 |
| 14 | 0 | 2.56966E-04 | -3.90543E-05 | 0 |
| 15 | 0 | -9.42772E-04 | 2.13813E-05 | 0 |
| 16 | 0 | 1.59189E-04 | 2.15085E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 64.555 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 5.94 | mm | 0.0238 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 10.29 | mm | 0.0412 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
