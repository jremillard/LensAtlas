# Zoom lens, 8 elements, 29.09 to 109.59 mm, f/5.75 to 9.5

- lens: US5587840A/example-11
- source: US5587840A
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.09 to 109.59
- f_number: 5.75 to 9.5
- half_field_deg: 36.65 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 29.09 to 109.59 mm at f/5.75 to 9.5, with a half field of 36.65 to
11.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d13 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.09 | 5.75 | 36.65 | 0.5 | 3.51 | 2.91 | 12 | 5.457592 |
| 2 | 43.38 | not given | not given | 3.31 | 4.64 | 6.55 | 8.37 | 14.065234 |
| 3 | 109.59 | 9.5 | 11.15 | 14.28 | 9.34 | 12.39 | 2.53 | 48.45357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.683 | 3.31 | 1.48749 / 70.2 | element 1 |
| 2 | -37.723 | 0.1 | air |  |
| 3 | -36.465 | 1.25 | 1.846659 / 23.8 | element 2 |
| 4 | -199.544 | d4 | air |  |
| 5 | 16.566 | 2.56 | 1.740769 / 27.8 | element 3 |
| 6 | 25.961 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -10.615 | 1.13 | 1.882997 / 40.8 | element 4 |
| 9 | -17.252 | 0.19 | air |  |
| 10 | 51.259 | 3.26 | 1.48749 / 70.2 | element 5 |
| 11 | -23.833 | 0.13 | air |  |
| 12 | -369.812 | 4.01 | 1.583126 / 59.4 | element 6 |
| 13 | -14.375 | d13 | air | asphere |
| 14 | -10.361 | 0.13 | 1.52421 | element 7, asphere |
| 15 | -14.923 | 1.88 | 1.804 / 46.6 | element 8 |
| 16 | -164.429 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.01199 | 1.90059E-05 | 8.20044E-07 | -7.36515E-09 | -7.16646E-13 |
| 14 | -1.08274 | 6.67839E-05 | 7.53885E-07 | -8.83717E-09 | 2.60189E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.09 | mm | 0.116 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 43.38 | mm | 0.174 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 109.59 | mm | 0.438 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
