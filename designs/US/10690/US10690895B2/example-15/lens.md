# Zoom lens, 16 elements, 12.394 to 98.395 mm, f/4.08

- lens: US10690895B2/example-15
- source: US10690895B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.394 to 98.395
- f_number: 4.08
- half_field_deg: 42.2 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 6 aspheric surfaces. The focal length is 12.394 to 98.395 mm at
f/4.08, with a half field of 42.2 to 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.394 | 4.08 | 42.2 | 0.6 | 54.446 | 1.804 | 19.374 | 27.235 |
| 2 | 34.614 | 4.08 | 17.05 | 15.33 | 12.902 | 11.287 | 10.356 | 26.77 |
| 3 | 98.395 | 4.08 | 6 | 54.232 | 2.101 | 17.737 | 9.012 | 21.664 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.723 | 2.2 | 1.85478 / 24.8 | element 1 |
| 2 | 65.506 | 6.652 | 1.497 / 81.54 | element 2 |
| 3 | 902.604 | 0.15 | air |  |
| 4 | 78.718 | 4.955 | 1.6516 / 58.55 | element 3 |
| 5 | 315.968 | d5 | air |  |
| 6 | 650.849 | 1.8 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 16.021 | 9.118 | air | asphere |
| 8 | -44.184 | 1.2 | 1.497 / 81.54 | element 5 |
| 9 | 21.518 | 5.812 | 1.92119 / 23.96 | element 6 |
| 10 | -626.313 | 0.913 | air |  |
| 11 | -70.937 | 1.2 | 2.00069 / 25.46 | element 7 |
| 12 | 164.529 | d12 | air |  |
| 13 | infinity | 0.978 | air | stop |
| 14 | 24.562 | 3.334 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -49.96 | 0.769 | air | asphere |
| 16 | -91.78 | 1 | 1.883 / 40.76 | element 9 |
| 17 | 41.364 | 3.116 | 1.497 / 81.54 | element 10 |
| 18 | -41.479 | 1.128 | air |  |
| 19 | 69.211 | 1 | 2.001 / 29.13 | element 11 |
| 20 | 33.816 | 5.038 | 1.497 / 81.54 | element 12 |
| 21 | -17.742 | d21 | air | asphere |
| 22 | -387.298 | 2.322 | 1.75211 / 25.05 | element 13 |
| 23 | -16.503 | 1 | 1.7432 / 49.34 | element 14 |
| 24 | 15.857 | d24 | air | asphere |
| 25 | 36.916 | 8.589 | 1.497 / 81.54 | element 15 |
| 26 | -19.371 | 1.4 | 1.92286 / 20.88 | element 16 |
| 27 | -28.706 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.3145E-05 | -6.5845E-08 | 1.4733E-10 | -1.2121E-13 |
| 7 | 0.0867 | 6.5478E-06 | -2.4918E-08 | -4.0563E-10 | 2.45E-13 |
| 14 | 0 | 9.3433E-07 | 2.6679E-07 | 1.9714E-09 | 0 |
| 15 | 0 | 6.59E-05 | 3.3926E-07 | 2.5984E-09 | 0 |
| 21 | 0 | 1.1164E-06 | -2.8877E-08 | 2.0108E-10 | 0 |
| 24 | 0.7014 | -3.684E-05 | -1.7126E-07 | -1.6182E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.394 | mm | 0.0496 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.235 | mm | 0.109 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 34.614 | mm | 0.138 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.77 | mm | 0.107 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 98.395 | mm | 0.394 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21.664 | mm | 0.0867 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
