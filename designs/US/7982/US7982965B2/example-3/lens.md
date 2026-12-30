# Zoom lens, 9 elements, 9.99 to 30 mm, f/3.78 to 7.43

- lens: US7982965B2/example-3
- source: US7982965B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.99 to 30
- f_number: 3.78 to 7.43
- half_field_deg: 40.75 to 15.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith
and method for manufacturing the zoom lens". It has 9 elements and 3 aspheric surfaces. The focal
length is 9.99 to 30 mm at f/3.78 to 7.43, with a half field of 40.75 to 15.35 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 9.99 | 3.78 | 40.75 | 32.5814 | 15.5729 | 0.500808 |
| 2 | 19.99 | 5.6 | 22.45 | 8.8953 | 26.864 | 0.5015 |
| 3 | 30 | 7.43 | 15.35 | 1 | 38.1671 | 0.502235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.28 | 1.3 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 8.7 | 9.0142 | air | asphere |
| 3 | -114.647 | 1.6647 | 1.6935 / 53.2 | element 2 |
| 4 | 46.2589 | 0.1 | air |  |
| 5 | 23.4802 | 3.4348 | 1.902 / 25.1 | element 3 |
| 6 | 86.7048 | d6 | air |  |
| 7 | 11.1533 | 2.7 | 1.816 / 46.62 | element 4 |
| 8 | 6.4045 | 2.7 | 1.60729 / 59.38 | element 5 |
| 9 | 22.207 | 3 | air |  |
| 10 | infinity | 0.7015 | air | stop |
| 11 | 10.9429 | 2.6859 | 1.5588 / 62.56 | element 6, asphere |
| 12 | 13.6285 | 1.0895 | air |  |
| 13 | 85.4236 | 2.7 | 1.801 / 34.97 | element 7 |
| 14 | 10.0059 | 2.4961 | 1.603 / 65.44 | element 8 |
| 15 | -19.9649 | d15 | air |  |
| 16 | 23.2917 | 2 | 1.48749 / 70.23 | element 9 |
| 17 | 21.6426 | 3 | air |  |
| 18 | infinity | 3 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.6705 | -1.4385E-05 | -3.3968E-07 | 1.4085E-09 | -2.4626E-12 |
| 2 | -0.9925 | 1.0188E-04 | -2.2274E-07 | -3.1358E-09 | 2.402E-11 |
| 11 | -0.6982 | -3.1E-05 | 9.3926E-07 | -2.191E-08 | 7.0187E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.99 | mm | 0.04 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19.99 | mm | 0.08 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
