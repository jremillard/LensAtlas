# Zoom lens, 7 elements, 28.95 to 68 mm, f/5.7 to 8

- lens: US5844725A/example-3
- source: US5844725A
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 68
- f_number: 5.7 to 8
- half_field_deg: 36.75 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.95 to 68 mm at f/5.7 to 8, with a half field of 36.75 to 17.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.95 | 5.7 | 36.75 | 13.76 | 6.314351 |
| 2 | 45.56 | not given | not given | 6.88 | 23.806618 |
| 3 | 68 | 8 | 17.65 | 2.93 | 47.43955 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.5 | 1.5 | 1.69895 / 30.1 | element 1 |
| 2 | 200.26 | 1.63 | air |  |
| 3 | -16.77 | 1.3 | 1.6691 / 55.4 | element 2 |
| 4 | 39.61 | 1.21 | air | asphere |
| 5 | 34.15 | 3.11 | 1.51633 / 64.2 | element 3 |
| 6 | -19.4 | 1.8 | air |  |
| 7 | 41.23 | 0.9 | 1.80518 / 25.4 | element 4 |
| 8 | 20.19 | 3.61 | 1.51633 / 64.2 | element 5 |
| 9 | -14 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -27.02 | 3.14 | 1.6727 / 32.1 | element 6 |
| 12 | -15.5 | 3.86 | air |  |
| 13 | -10.94 | 1.5 | 1.7432 / 49.3 | element 7, asphere |
| 14 | -220.38 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.188E-04 | 6.421E-07 | 0 | 0 |
| 13 | 0 | 3.257E-05 | 2.639E-07 | -5.244E-09 | 8.606E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 45.56 | mm | 0.182 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
