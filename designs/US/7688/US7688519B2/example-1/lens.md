# Zoom lens, 12 elements, 5.96 to 56.31 mm, f/2.88 to 4.33

- lens: US7688519B2/example-1
- source: US7688519B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.96 to 56.31
- f_number: 2.88 to 4.33
- half_field_deg: 30.9 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.96 to 56.31
mm at f/2.88 to 4.33, with a half field of 30.9 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.96 | 2.88 | 30.9 | 1.09 | 10.9 | 3.96 | 7.76 | 6.49 | 0.495523 |
| 2 | 15.03 | not given | not given | 8.5 | 4.12 | 1.52 | 13.33 | 10.13 | 0.495853 |
| 3 | 56.31 | 4.33 | 3.6 | 17.76 | 1.6 | 0.65 | 22.82 | 4.03 | 0.502316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.084 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 19.623 | 4.4 | 1.496999 / 81.5 | element 2 |
| 3 | 692.725 | 0.15 | air |  |
| 4 | 22.287 | 2.65 | 1.603112 / 60.6 | element 3 |
| 5 | 83.412 | d5 | air |  |
| 6 | -44.328 | 0.65 | 1.882997 / 40.8 | element 4, asphere |
| 7 | 7.975 | 2.4 | air |  |
| 8 | infinity | 8.8 | 2.0033 / 28.3 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | 108.169 | 0.55 | 1.772499 / 49.6 | element 5 |
| 11 | 9.326 | 0.47 | air |  |
| 12 | 9.564 | 1.55 | 1.92286 / 18.9 | element 6 |
| 13 | 20.893 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 23.802 | 1 | 1.772499 / 49.6 | element 7, asphere |
| 16 | 44.427 | d16 | air |  |
| 17 | 7.635 | 2.15 | 1.693501 / 53.2 | element 8, asphere |
| 18 | 59.45 | 1.53 | air |  |
| 19 | 17.036 | 0.55 | 1.84666 / 23.9 | element 9 |
| 20 | 6.502 | 0.75 | air |  |
| 21 | 25.637 | 1.2 | 1.603112 / 60.6 | element 10 |
| 22 | -34.014 | d22 | air |  |
| 23 | 18.301 | 2.7 | 1.603112 / 60.6 | element 11 |
| 24 | -16.384 | 0.3 | air |  |
| 25 | -17.932 | 0.55 | 1.92286 / 18.9 | element 12 |
| 26 | -32.789 | d26 | air |  |
| 27 | infinity | 2 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 15.1736 | 1.85461E-04 | -9.02884E-07 | -3.10691E-08 | 1.1955E-09 | -1.22545E-11 |
| 15 | 4.53019 | -3.09819E-05 | 3.23536E-09 | -1.36E-07 | 2.22415E-09 | 0 |
| 17 | -0.440287 | -4.81219E-05 | -2.43245E-06 | 3.65244E-07 | -1.28667E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.96 | mm | 0.0238 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.03 | mm | 0.0601 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 56.31 | mm | 0.225 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
