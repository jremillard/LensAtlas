# Zoom lens, 13 elements, 4.25 to 62.45 mm, f/1.7 to 2.9

- lens: US10502937B2/example-17
- source: US10502937B2
- example: Example 17, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 62.45
- f_number: 1.7 to 2.9
- half_field_deg: 41.49 to 3.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 8 aspheric surfaces. The focal length is
4.25 to 62.45 mm at f/1.7 to 2.9, with a half field of 41.49 to 3.18 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.25 | 1.7 | 41.49 | 0.6 | 43.88 | 13.84 | 1.7 | 7.06 | 0.007381 |
| 2 | 16.29 | 2.25 | 11.83 | 28.03 | 16.45 | 7.79 | 5.25 | 9.56 | 0.00611 |
| 3 | 62.45 | 2.9 | 3.18 | 43.33 | 1.15 | 1.37 | 15.09 | 6.14 | -0.001523 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.583 | 1.6 | 2.001 / 29.13 | element 1 |
| 2 | 42.537 | 9.27 | 1.5725 / 57.74 | element 2 |
| 3 | 2639.872 | 0.25 | air |  |
| 4 | 47.965 | 6.42 | 1.7725 / 49.6 | element 3 |
| 5 | 574.373 | d5 | air |  |
| 6 | 134.598 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 9.8 | 8.29 | air |  |
| 8 | -19.261 | 1 | 1.75501 / 51.16 | element 5, asphere |
| 9 | 23.427 | 0.5 | air | asphere |
| 10 | 39.761 | 4 | 2.001 / 29.13 | element 6 |
| 11 | -38.266 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 15.262 | 5.68 | 1.7645 / 49.09 | element 7, asphere |
| 14 | -124.392 | 1.59 | air | asphere |
| 15 | 28.88 | 1 | 1.85025 / 30.05 | element 8 |
| 16 | 9.83 | 4.4 | 1.43875 / 94.66 | element 9 |
| 17 | -26.249 | d17 | air |  |
| 18 | 1170.605 | 1 | 1.53071 / 55.69 | element 10, asphere |
| 19 | 13.196 | d19 | air | asphere |
| 20 | 22.608 | 4.15 | 1.53071 / 55.69 | element 11, asphere |
| 21 | -44.164 | 0.48 | air | asphere |
| 22 | -33.947 | 1 | 1.78472 / 25.68 | element 12 |
| 23 | 8 | 5.1 | 1.8919 / 37.13 | element 13 |
| 24 | -22.991 | 1.41 | air |  |
| 25 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.1 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.4 | air |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.59538E-05 | 1.24894E-06 | -4.30344E-08 | 5.20431E-10 | -2.97226E-12 |
| 9 | 0 | -5.09126E-05 | 3.60788E-07 | -1.1527E-08 | 5.81889E-11 | 0 |
| 13 | 0 | -1.98329E-05 | 2.65626E-08 | 0 | 0 | 0 |
| 14 | 0 | 4.2936E-05 | 3.62189E-08 | 0 | 0 | 0 |
| 18 | 0 | 3.66944E-05 | 0 | 0 | 0 | 0 |
| 19 | 0 | 3.18078E-05 | 0 | 0 | 0 | 0 |
| 20 | 0 | 7.66172E-05 | -3.23939E-07 | 0 | 0 | 0 |
| 21 | 0 | 2.75164E-04 | -1.0954E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00028 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.49 deg, position 1 | 3.57 | mm | 0.0714 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 16.29 | mm | 0.0652 | printed | TABLE-US-00028 or the text next to it |
| f_3 | focal length | position 3 | 62.45 | mm | 0.25 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
