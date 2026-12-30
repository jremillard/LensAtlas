# Zoom lens, 13 elements, 5.2 to 35 mm, f/3.72 to 5.14

- lens: US7623298B2/example-4
- source: US7623298B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 35
- f_number: 3.72 to 5.14
- half_field_deg: 40.09 to 6.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus, and portable
information terminal apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 5.2
to 35 mm at f/3.72 to 5.14, with a half field of 40.09 to 6.76 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d20 | d23 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.72 | 40.09 | 17.8647 | 0.5 | 5.8449 | 1 | 15.5014 | 0.799964 |
| 2 | 13.5 | 5.89 | not given | 7.3474 | 1.3217 | 0.5 | 2.3403 | 29.1941 | 0.799973 |
| 3 | 35 | 5.14 | 6.76 | 0.5 | 17.636 | 0.5 | 21.4999 | 0.5663 | 0.800012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8856.997 | 1 | 1.864 / 40.58 | element 1, asphere |
| 2 | 12.948 | 5.3 | air | asphere |
| 3 | infinity | 6.6 | 1.92286 / 18.9 |  |
| 4 | infinity | 6.6 | 1.92286 / 18.9 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | 44.558 | 1 | 1.834 / 37.16 | element 2 |
| 7 | 13.687 | 1.88 | 1.80518 / 25.42 | element 3 |
| 8 | 22.701 | d8 | air |  |
| 9 | 18.333 | 2.85 | 1.8061 / 40.88 | element 4, asphere |
| 10 | -84.847 | 0.1 | air |  |
| 11 | 38.401 | 1 | 1.84666 / 23.78 | element 5 |
| 12 | 18.002 | 4.43 | 1.497 / 81.54 | element 6 |
| 13 | -16.661 | d13 | air |  |
| 14 | -13.135 | 1 | 1.8061 / 40.88 | element 7 |
| 15 | 20.059 | 0.1 | air |  |
| 16 | 12.944 | 1.53 | 1.80809 / 22.76 | element 8 |
| 17 | -24.619 | 0.5 | air |  |
| 18 | infinity | 0.5 | air | stop |
| 19 | -45.768 | 1 | 1.7432 / 49.29 | element 9 |
| 20 | 7.508 | d20 | air | asphere |
| 21 | 13.038 | 3.17 | 1.497 / 81.54 | element 10, asphere |
| 22 | -7 | 1 | 1.80518 / 25.42 | element 11 |
| 23 | -10.526 | d23 | air |  |
| 24 | 47.772 | 3.05 | 1.48749 / 70.24 | element 12, asphere |
| 25 | -7.939 | 1 | 1.7495 / 35.28 | element 13 |
| 26 | -16.987 | d26 | air |  |
| 27 | infinity | 0.8 | 1.5 / 64 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.95E-04 | -2.01E-06 | 1.07E-08 | -2.65E-11 |
| 2 | 0 | 2.88E-04 | -2.25E-07 | 1.29E-08 | 2.44E-11 |
| 9 | 0 | -5.21E-05 | 1.19E-08 | -2.59E-10 | 1.03E-12 |
| 20 | 0 | -4.33E-04 | -5.36E-06 | 1.16E-06 | -7.8E-08 |
| 21 | 0 | -2.87E-04 | 7.1E-07 | 1.49E-07 | -2.46E-09 |
| 24 | 0 | 1.33E-04 | 1.36E-06 | -3.54E-08 | 2.56E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
