# Zoom lens, 9 elements, 5.04 to 48.3 mm, f/3.5 to 6

- lens: US7643219B2/example-1
- source: US7643219B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.04 to 48.3
- f_number: 3.5 to 6
- half_field_deg: 42.98 to 4.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.04 to 48.3 mm at f/3.5
to 6, with a half field of 42.98 to 4.66 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 3.5 | 42.975 | 0.6 | 15.1 | 3.56 | 6.015045 |
| 2 | 7.97 | 3.55 | 27.765 | 0.19 | 9.74 | 8.51 | 5.919443 |
| 3 | 16.99 | 5.16 | 13.12 | 6.57 | 6.17 | 17.5 | 4.620359 |
| 4 | 35.01 | 6.43 | 6.53 | 14.04 | 2.84 | 24.97 | 5.476992 |
| 5 | 48.3 | 6 | 4.655 | 19.35 | 1.44 | 22.06 | 4.882327 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.641 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.511 | 0.71 | air |  |
| 3 | 17.37 | 2.5 | 1.7725 / 49.6 | element 2 |
| 4 | 112.371 | d4 | air |  |
| 5 | -79.898 | 0.8 | 1.883 / 40.76 | element 3, asphere |
| 6 | 7.108 | 2.17 | air | asphere |
| 7 | 84.762 | 1.96 | 1.94595 / 17.98 | element 4 |
| 8 | -15.078 | 0.7 | 1.883 / 40.76 | element 5 |
| 9 | 97.091 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 6.103 | 2.21 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -20 | 0.1 | air | asphere |
| 13 | 5.254 | 1.45 | 1.7725 / 49.6 | element 7 |
| 14 | 11.559 | 0.45 | 2.00068 / 25.47 | element 8 |
| 15 | 3.571 | d15 | air |  |
| 16 | 242.641 | 2.32 | 1.7433 / 49.33 | element 9 |
| 17 | -12.988 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.49085E-04 | 2.48124E-05 | -5.03579E-07 | 3.54445E-09 |
| 6 | 0 | -1.31642E-04 | 1.82019E-05 | 6.59813E-07 | 7.20635E-09 |
| 9 | 0 | -3.59447E-04 | 3.22167E-06 | -3.61826E-07 | -5.40868E-10 |
| 11 | 0 | -4.78685E-04 | 9.56255E-07 | -1.07325E-06 | -6.93724E-08 |
| 12 | 0 | 3.11129E-04 | -4.51312E-06 | -1.17499E-06 | -3.41016E-08 |
| 17 | 0 | 4E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.975 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.97 | mm | 0.0319 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16.99 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 35.01 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 48.3 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
