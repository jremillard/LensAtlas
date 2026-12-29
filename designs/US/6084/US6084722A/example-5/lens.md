# Zoom lens, 14 elements, 1 to 16.08 mm, f/1.65 to 2.66

- lens: US6084722A/example-5
- source: US6084722A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.08
- f_number: 1.65 to 2.66
- half_field_deg: 27.95 to 1.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 14 elements and 2 aspheric surfaces. The focal length is 1 to 16.08 mm at f/1.65
to 2.66, with a half field of 27.95 to 1.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.18 | 7.64 | 3.69 | 0.71 | 0.550631 |
| 2 | 7.69 | not given | not given | 6.33 | 1.49 | 2.69 | 1.71 | 0.551099 |
| 3 | 16.08 | 2.66 | 1.9 | 7.5 | 0.32 | 3.69 | 0.71 | 0.549375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.217 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.567 | 0.99 | 1.603112 / 60.7 | element 2 |
| 3 | -150.322 | 0.04 | air |  |
| 4 | 7.145 | 0.58 | 1.712995 / 53.8 | element 3 |
| 5 | 18.637 | d5 | air |  |
| 6 | 10.47 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.585 | 0.49 | air |  |
| 8 | -70.193 | 0.14 | 1.804 / 46.6 | element 5 |
| 9 | 13.662 | 0.26 | air |  |
| 10 | -3.438 | 0.12 | 1.696797 / 55.5 | element 6 |
| 11 | 11.833 | 0.09 | air |  |
| 12 | 4.726 | 0.5 | 1.84666 / 23.8 | element 7 |
| 13 | -10.646 | d13 | air |  |
| 14 | infinity | 0.56 | air | stop |
| 15 | -6.993 | 0.14 | 1.772499 / 49.6 | element 8 |
| 16 | 4.382 | 0.42 | 1.84666 / 23.8 | element 9 |
| 17 | 13.013 | 0.15 | air |  |
| 18 | 5.89 | 0.85 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -3.329 | 0.17 | 1.84666 / 23.8 | element 11 |
| 20 | -4.646 | d20 | air |  |
| 21 | 9.039 | 0.51 | 1.583126 / 59.4 | element 12, asphere |
| 22 | -44.849 | 0.03 | air |  |
| 23 | 4.69 | 0.18 | 1.84666 / 23.8 | element 13 |
| 24 | 2.832 | 0.96 | 1.48749 / 70.2 | element 14 |
| 25 | -7.4 | d25 | air |  |
| 26 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 27 | infinity | 0.71 | air |  |
| 28 | infinity | 0.24 | 1.55 / 60 |  |
| 29 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 30 | infinity | 0.43 | 1.52 / 64 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 1.47237 | -5.00687E-03 | 2.11113E-04 | -1.21073E-04 | 2.00364E-05 |
| 21 | 8.42316 | -2.36245E-03 | -1.5278E-04 | 3.97469E-05 | -6.57634E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.69 | mm | 0.0308 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16.08 | mm | 0.0643 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
