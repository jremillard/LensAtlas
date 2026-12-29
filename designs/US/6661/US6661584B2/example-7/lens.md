# Zoom lens, 11 elements, 38.1 to 150.7 mm, f/4.95 to 12.05

- lens: US6661584B2/example-7
- source: US6661584B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.1 to 150.7
- f_number: 4.95 to 12.05
- half_field_deg: 29.6 to 8.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 38.1 to 150.7 mm at f/4.95 to
12.05, with a half field of 29.6 to 8.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 38.1 | 4.95 | 29.6 | 0.56 | 5.45 | 10.24 | 8.413708 |
| 2 | 57.8 | not given | not given | 3.24 | 5.15 | 6.73 | 21.090741 |
| 3 | 150.7 | 12.05 | 8.15 | 13.24 | 5.9 | 0.81 | 68.285754 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.747 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -28.592 | 0.12 | air |  |
| 3 | 34.207 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | -34.207 | d4 | air |  |
| 5 | -30.633 | 0.7 | 1.804 / 46.6 | element 3 |
| 6 | 175.206 | 1.22 | air |  |
| 7 | 571.45 | 1.4 | 1.84666 / 23.9 | element 4 |
| 8 | -37.312 | 0.7 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -11.752 | 0.9 | 1.66532 / 55.4 | element 5, asphere |
| 11 | -25.476 | 1.31 | air |  |
| 12 | -34.469 | 1.95 | 1.48749 / 70.2 | element 6 |
| 13 | -11.041 | 0.62 | air |  |
| 14 | 24.008 | 0.8 | 1.84666 / 23.9 | element 7 |
| 15 | 14.37 | 4 | 1.51633 / 64.2 | element 8 |
| 16 | -30.964 | d16 | air |  |
| 17 | -39.262 | 2.65 | 1.84666 / 23.9 | element 9 |
| 18 | -16.618 | 0.13 | air |  |
| 19 | -19.485 | 1.15 | 1.772499 / 49.6 | element 10 |
| 20 | 94.444 | 4.47 | air |  |
| 21 | -14.178 | 1.3 | 1.772499 / 49.6 | element 11 |
| 22 | -50.927 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -4.59133E-05 | -7.0395E-07 | -1.78135E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.1 | mm | 0.152 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 57.8 | mm | 0.231 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 150.7 | mm | 0.603 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
