# Zoom lens, 18 elements, 4.85 to 173.47 mm, f/1.67 to 3.99

- lens: US10656399B2/example-2
- source: US10656399B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 173.47
- f_number: 1.67 to 3.99
- half_field_deg: 32.7 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 18 elements and 5 aspheric surfaces. The focal length is
4.85 to 173.47 mm at f/1.67 to 3.99, with a half field of 32.7 to 1.02 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d17 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.67 | 32.695 | 0.61 | 47.76 | 18.49 | 5.96 |
| 2 | 28.43 | 2.89 | 6.17 | 32.21 | 16.15 | 7.28 | 17.17 |
| 3 | 173.47 | 3.99 | 1.025 | 46.16 | 2.2 | 18.44 | 6.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 457.432 | 1.46 | 1.7725 / 49.6 | element 1 |
| 2 | 72.501 | 11.41 | 1.43875 / 94.93 | element 2 |
| 3 | -186.335 | 1.28 | air |  |
| 4 | 104.633 | 1 | 1.741 / 52.64 | element 3 |
| 5 | 56.694 | 7.97 | 1.43875 / 94.93 | element 4 |
| 6 | 2211.34 | 0.1 | air |  |
| 7 | 54.546 | 7.35 | 1.43875 / 94.93 | element 5 |
| 8 | 533.939 | 0.1 | air |  |
| 9 | 45.012 | 5.99 | 1.43875 / 94.93 | element 6 |
| 10 | 181.373 | d10 | air |  |
| 11 | 83.775 | 1.1 | 1.75501 / 51.16 | element 7, asphere |
| 12 | 7.25 | 4.5 | air |  |
| 13 | -11.897 | 0.52 | 1.7725 / 49.6 | element 8 |
| 14 | -127.637 | 0.46 | air |  |
| 15 | 27.639 | 3 | 1.84666 / 23.78 | element 9 |
| 16 | -28.203 | 0.5 | 1.72916 / 54.68 | element 10 |
| 17 | 265.802 | d17 | air |  |
| 18 | infinity | 1.2 | air | stop |
| 19 | 18.408 | 5 | 1.497 / 81.54 | element 11, asphere |
| 20 | -74.837 | 0.66 | air | asphere |
| 21 | -1482.452 | 0.7 | 1.90043 / 37.37 | element 12 |
| 22 | 144.876 | 3.7 | 1.497 / 81.61 | element 13 |
| 23 | -22.817 | 0.2 | air |  |
| 24 | 102.675 | 0.6 | 1.7725 / 49.6 | element 14 |
| 25 | 22.345 | d25 | air |  |
| 26 | 19.296 | 5.3 | 1.43875 / 94.93 | element 15, asphere |
| 27 | -17.975 | 0.6 | 1.84666 / 23.78 | element 16 |
| 28 | -23.522 | d28 | air |  |
| 29 | 36.51 | 0.7 | 1.883 / 40.76 | element 17, asphere |
| 30 | 8.416 | 3.39 | 1.53172 / 48.84 | element 18 |
| 31 | -26.527 | 6.11 | air |  |
| 32 | infinity | 2.1 | 1.51633 / 64.14 |  |
| 33 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.52808E-05 | -3.98573E-07 | 3.41394E-10 |
| 19 | 0 | -1.92794E-05 | 1.64334E-07 | 0 |
| 20 | 0 | 5.13923E-05 | 2.41278E-07 | 0 |
| 26 | 0 | -2.62052E-05 | 0 | 0 |
| 29 | 0 | -1.8081E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.695 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 173.47 | mm | 0.694 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
