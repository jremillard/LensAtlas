# Zoom lens, 19 elements, 4.85 to 242.44 mm, f/1.64 to 5.03

- lens: US10656399B2/example-8
- source: US10656399B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 242.44
- f_number: 1.64 to 5.03
- half_field_deg: 32.44 to 0.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 19 elements and 4 aspheric surfaces. The focal length is
4.85 to 242.44 mm at f/1.64 to 5.03, with a half field of 32.44 to 0.72 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d10 | d17 | d25 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.64 | 32.44 | 0.6 | 47.61 | 19.13 | 10.86 |
| 2 | 28.43 | 2.64 | 6.18 | 32.7 | 15.51 | 9.54 | 20.45 |
| 3 | 242.44 | 5.03 | 0.725 | 46.07 | 2.14 | 26.46 | 3.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 569.979 | 1.46 | 1.7725 / 49.6 | element 1 |
| 2 | 75.985 | 10.73 | 1.43875 / 94.93 | element 2 |
| 3 | -187.012 | 0.6 | air |  |
| 4 | 104.241 | 1 | 1.72916 / 54.68 | element 3 |
| 5 | 51.286 | 8.25 | 1.43875 / 94.93 | element 4 |
| 6 | 1012.541 | 0.1 | air |  |
| 7 | 54.835 | 7.33 | 1.43875 / 94.93 | element 5 |
| 8 | 1331.77 | 0.1 | air |  |
| 9 | 40.745 | 5.79 | 1.43875 / 94.93 | element 6 |
| 10 | 150.235 | d10 | air |  |
| 11 | 46.74 | 1.1 | 1.76802 / 49.24 | element 7, asphere |
| 12 | 7.127 | 4.5 | air |  |
| 13 | -14.834 | 0.52 | 1.755 / 52.32 | element 8 |
| 14 | 38.247 | 0.46 | air |  |
| 15 | 19.906 | 3 | 1.85478 / 24.8 | element 9 |
| 16 | -33.296 | 0.5 | 1.72916 / 54.68 | element 10 |
| 17 | 160.36 | d17 | air |  |
| 18 | infinity | 1.2 | air | stop |
| 19 | 19.988 | 4 | 1.55332 / 71.68 | element 11, asphere |
| 20 | -34.874 | 0.2 | air | asphere |
| 21 | 2525.427 | 0.7 | 1.83481 / 42.71 | element 12 |
| 22 | 42.994 | 3.5 | 1.43875 / 94.93 | element 13 |
| 23 | -22.122 | 3.91 | air |  |
| 24 | -74.625 | 0.6 | 1.7725 / 49.6 | element 14 |
| 25 | 25.494 | d25 | air |  |
| 26 | 45.576 | 2.6 | 1.43875 / 94.93 | element 15 |
| 27 | -26.761 | 0.1 | air |  |
| 28 | 20.252 | 2.5 | 1.43875 / 94.93 | element 16 |
| 29 | -28.566 | 0.6 | 1.85025 / 30.05 | element 17 |
| 30 | -59.7 | d30 | air |  |
| 31 | 23.83 | 0.7 | 1.883 / 40.76 | element 18, asphere |
| 32 | 7.22 | 3 | 1.53172 / 48.84 | element 19 |
| 33 | -73.609 | 0.2 | air |  |
| 34 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 35 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 2.84705E-05 | -3.53782E-07 | 5.86186E-10 |
| 19 | 0 | -1.99519E-05 | 1.14949E-07 | 0 |
| 20 | 0 | 4.73315E-05 | 1.07728E-07 | 0 |
| 31 | 0 | -2.34219E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.44 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 242.44 | mm | 0.97 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
