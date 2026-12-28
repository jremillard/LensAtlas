# Zoom lens, 15 elements, 12.25 to 98.042 mm, f/4.08 to 4.05

- lens: US10656398B2/example-1
- source: US10656398B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.25 to 98.042
- f_number: 4.08 to 4.05
- half_field_deg: 41.7 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 15 elements and 8 aspheric surfaces. The focal length is 12.25 to 98.042 mm at f/4.08
to 4.05, with a half field of 41.7 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d16 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.25 | 4.082 | 41.7 | 0.641 | 19.976 | 9.84 | 1.993 | 4.745 |
| 2 | 34.428 | 4.07 | 17.05 | 20.611 | 6.65 | 5.993 | 8.426 | 15.485 |
| 3 | 98.042 | 4.053 | 6.1 | 46.138 | 1.513 | 1.532 | 16.174 | 17.335 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.514 | 1.4 | 1.90366 / 31.32 | element 1 |
| 2 | 43.202 | 7.5 | 1.497 / 81.61 | element 2 |
| 3 | 344.317 | 0.2 | air |  |
| 4 | 63.135 | 4.2 | 1.497 / 81.61 | element 3 |
| 5 | 222.298 | d5 | air |  |
| 6 | 468.367 | 1.2 | 1.80139 / 45.45 | element 4, asphere |
| 7 | 13.283 | 5.632 | air | asphere |
| 8 | -43.235 | 1.218 | 1.804 / 46.58 | element 5 |
| 9 | 94.296 | 0.15 | air |  |
| 10 | 105.915 | 2.674 | 1.85478 / 24.8 | element 6 |
| 11 | -37.594 | 2.241 | air |  |
| 12 | -14.22 | 0.9 | 1.497 / 81.61 | element 7, asphere |
| 13 | 1214.972 | 0.1 | air | asphere |
| 14 | 78.971 | 2.2 | 1.8 / 29.84 | element 8 |
| 15 | -105.866 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 17.072 | 6.696 | 1.58913 / 61.14 | element 9, asphere |
| 18 | -41.817 | 0.379 | air | asphere |
| 19 | 37.316 | 4.232 | 1.497 / 81.61 | element 10 |
| 20 | -38.028 | 0.1 | air |  |
| 21 | 7385.309 | 0.8 | 1.91082 / 35.25 | element 11 |
| 22 | 11.565 | 6.395 | 1.497 / 81.61 | element 12 |
| 23 | -39.166 | d23 | air |  |
| 24 | 888.684 | 0.7 | 1.71999 / 50.23 | element 13 |
| 25 | 13.659 | 1.8 | 1.8081 / 22.76 | element 14 |
| 26 | 18.913 | d26 | air |  |
| 27 | 36.24 | 6 | 1.497 / 81.61 | element 15, asphere |
| 28 | -44.083 | 15.7 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.5765E-06 | 2.0798E-07 | -8.1344E-10 | 1.2111E-12 |
| 7 | 0 | -3.9505E-05 | 2.7652E-07 | -1.5931E-09 | 2.8563E-11 |
| 12 | 0 | -1.3529E-05 | 3.9708E-07 | 6.2625E-10 | -1.5563E-11 |
| 13 | 0 | -1.4948E-05 | 4.4034E-07 | -2.8038E-09 | 3.4123E-13 |
| 17 | 0 | -3.1826E-05 | 9.3015E-09 | 2.7312E-10 | -2.3047E-12 |
| 18 | 0 | 3.73E-05 | -1.2953E-08 | 5.8604E-10 | -2.3311E-12 |
| 27 | 0 | 2.232E-05 | 1.2133E-08 | -2.442E-10 | 1.329E-13 |
| 28 | 0 | 3.2583E-05 | -3.6593E-08 | -1.9488E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.25 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.7 | mm | 0.0628 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 34.428 | mm | 0.138 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.7 | mm | 0.0628 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 98.042 | mm | 0.392 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.7 | mm | 0.0628 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
