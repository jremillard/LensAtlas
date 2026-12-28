# Zoom lens, 13 elements, 4.79 to 139.06 mm, f/1.2 to 4.5

- lens: US10133041B2/example-1
- source: US10133041B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 139.06
- f_number: 1.2 to 4.5
- half_field_deg: 34.92 to 1.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.79 to 139.06 mm at f/1.2 to
4.5, with a half field of 34.92 to 1.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79 | 1.2 | 34.92 | 0.5 | 22.77 | 10.23 | 6.58 |
| 2 | 23.99 | 2.8 | 7.51 | 15.48 | 7.79 | 2.95 | 13.85 |
| 3 | 139.06 | 4.5 | 1.285 | 22.02 | 1.25 | 15.8 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.419 | 1.4 | 1.85478 / 24.8 | element 1 |
| 2 | 36.381 | 7.06 | 1.55032 / 75.5 | element 2 |
| 3 | -672.762 | 0.15 | air |  |
| 4 | 39.7 | 3.97 | 1.497 / 81.61 | element 3 |
| 5 | 156.534 | 0.15 | air |  |
| 6 | 24.143 | 4.07 | 1.59282 / 68.62 | element 4 |
| 7 | 66.624 | d7 | air |  |
| 8 | -281.509 | 0.8 | 1.85075 / 40.16 | element 5, asphere |
| 9 | 6.138 | 3.01 | air | asphere |
| 10 | -11.515 | 0.5 | 1.883 / 40.76 | element 6 |
| 11 | 39.674 | 0.2 | air |  |
| 12 | 16.558 | 2 | 1.95906 / 17.47 | element 7 |
| 13 | -29.462 | 0.6 | 1.883 / 40.76 | element 8 |
| 14 | 208.972 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 15.025 | 5.73 | 1.80476 / 40.87 | element 9, asphere |
| 17 | -42.613 | 0.64 | air | asphere |
| 18 | 34.742 | 0.8 | 2.001 / 29.13 | element 10 |
| 19 | 10.672 | 7.04 | 1.497 / 81.61 | element 11 |
| 20 | -19.187 | 0.5 | air |  |
| 21 | infinity | 0.6 | 2.001 / 29.13 | element 12 |
| 22 | 19.262 | d22 | air |  |
| 23 | 11.339 | 5.9 | 1.4965 / 81.53 | element 13, asphere |
| 24 | -19.06 | d24 | air | asphere |
| 25 | infinity | 2.1 | 1.51633 / 64.14 |  |
| 26 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 7.34169E-04 | -3.04967E-05 | 5.7557E-07 | -4.09462E-09 | -1.80017E-12 | -3.28721E-14 |
| 9 | 0.178 | 7.01733E-04 | -4.97451E-07 | -7.7446E-07 | -1.54181E-08 | 5.91867E-10 | 3.15094E-11 |
| 16 | -1.506 | 1.28348E-05 | 9.9035E-08 | 1.47915E-10 | -7.94545E-12 | 6.29618E-14 | 0 |
| 17 | 4.047 | 6.91809E-05 | -9.47337E-08 | 6.68213E-10 | -6.66817E-12 | 4.292E-14 | 0 |
| 23 | 0.424 | -1.40443E-04 | -1.15485E-06 | 1.53732E-08 | -7.80184E-10 | 6.11828E-12 | 0 |
| 24 | -0.418 | 4.84814E-05 | -2.12615E-08 | -1.51684E-08 | -3.89414E-11 | 2.85947E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.92 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.99 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 139.06 | mm | 0.556 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
