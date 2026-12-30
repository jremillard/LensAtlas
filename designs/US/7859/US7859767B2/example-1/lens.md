# Zoom lens, 18 elements, 35.07 to 69.55 mm, f/2.88

- lens: US7859767B2/example-1
- source: US7859767B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.07 to 69.55
- f_number: 2.88
- half_field_deg: 31.65 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having the
same". It has 18 elements and 3 aspheric surfaces. The focal length is 35.07 to 69.55 mm at f/2.88,
with a half field of 31.65 to 17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 35.07 | 2.88 | 31.65 | 6.07 | 19.79 | 2 | 8.5 | 6.22 | 39.902334 |
| 2 | 51.07 | 2.88 | not given | 25.38 | 9.3 | 4.81 | 8.5 | 3.41 | 43.178566 |
| 3 | 69.55 | 2.88 | 17.3 | 42.07 | 3 | 6.22 | 8.5 | 2 | 47.554854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 490.28341 | 3.04 | 1.84666 / 23.9 | element 1 |
| 2 | 123.7407 | 8.29 | 1.60311 / 60.6 | element 2 |
| 3 | -954.2183 | 0.24 | air |  |
| 4 | 63.10844 | 6.76 | 1.713 / 53.9 | element 3 |
| 5 | 112.09599 | d5 | air |  |
| 6 | 95.5149 | 2 | 1.804 / 46.6 | element 4, asphere |
| 7 | 20.61594 | 9.12 | air |  |
| 8 | -66.54321 | 1.6 | 1.83481 / 42.7 | element 5 |
| 9 | 61.08195 | 0.24 | air |  |
| 10 | 41.82334 | 7.57 | 1.834 / 37.2 | element 6 |
| 11 | -44.46603 | 2.37 | air |  |
| 12 | -28.14821 | 1.44 | 1.804 / 46.6 | element 7 |
| 13 | -1279.86699 | 2.94 | 1.80518 / 25.4 | element 8 |
| 14 | -75.68364 | d14 | air |  |
| 15 | 47.40352 | 5.45 | 1.58913 / 61.1 | element 9 |
| 16 | -89.05641 | 1.5 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 52.34078 | 7.89 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -29.56759 | 2.1 | 1.84666 / 23.9 | element 11 |
| 20 | -49.27751 | d20 | air |  |
| 21 | -77.94245 | 2.45 | 1.84666 / 23.9 | element 12 |
| 22 | -38.0305 | 1.28 | 1.6968 / 55.5 | element 13 |
| 23 | 37.52523 | d23 | air |  |
| 24 | -50.61456 | 1.92 | 1.84666 / 23.9 | element 14 |
| 25 | -106.45206 | 2.96 | 1.804 / 46.6 | element 15 |
| 26 | -53.71499 | d26 | air |  |
| 27 | 910.35226 | 6.04 | 1.497 / 81.5 | element 16, asphere |
| 28 | -31.29675 | 0.25 | air |  |
| 29 | 37.25611 | 10.37 | 1.497 / 81.5 | element 17 |
| 30 | -34.41206 | 2 | 1.65412 / 39.7 | element 18 |
| 31 | 50.17749 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.62545E-06 | 1.38556E-09 | -4.84732E-12 | 1.28283E-14 |
| 18 | 0 | -5.42597E-06 | -7.14927E-09 | 6.49543E-12 | -2.45408E-14 |
| 27 | 0 | -4.10637E-06 | 9.14858E-09 | -3.78175E-11 | 7.62259E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.07 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 51.07 | mm | 0.204 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 69.55 | mm | 0.278 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the spaces also for an object at 0.5 m: d5 = 2.30, 20.63, 36.06; d14 = 23.56189,
  14.05, 9.01; d23 = 3.50; d26 = 11.22, 8.41, 7.00. The reference point of the 0.5 m is not said.
  This file has the values for infinity.
- The field of position 2 is not printed.
