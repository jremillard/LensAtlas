# Zoom lens, 6 elements, 28.95 to 101.55 mm, f/4.95 to 9.06

- lens: US5587840A/example-3
- source: US5587840A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 101.55
- f_number: 4.95 to 9.06
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.95 to 101.55 mm at f/4.95 to 9.06, with a half field of 36.75 to
12.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 28.95 | 4.95 | 36.75 | 1.17 | 3.16 | 12.52 | 5.445408 |
| 2 | 55.4 | not given | not given | 6.64 | 9.99 | 6.4 | 22.634282 |
| 3 | 101.55 | 9.06 | 12.05 | 13.21 | 17.1 | 2.37 | 48.278334 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.616 | 3.8 | 1.48749 / 70.2 | element 1 |
| 2 | -41.448 | 0.11 | air |  |
| 3 | -39.448 | 1.2 | 1.846659 / 23.8 | element 2 |
| 4 | 986.523 | d4 | air |  |
| 5 | 15.665 | 2.5 | 1.784723 / 25.7 | element 3 |
| 6 | 24.51 | d6 | air |  |
| 7 | infinity | 2.1 | air | stop |
| 8 | -10.437 | 1 | 1.846659 / 23.8 | element 4 |
| 9 | -14.514 | 0.85 | air |  |
| 10 | 44.541 | 5 | 1.583126 / 59.4 | element 5 |
| 11 | -12.942 | d11 | air | asphere |
| 12 | -9.722 | 1.5 | 1.743198 / 49.3 | element 6, asphere |
| 13 | -47.447 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.68018 | 1.92606E-06 | -1.71236E-07 | 8.58958E-09 | 0 |
| 12 | -0.882017 | 8.80573E-05 | -3.69884E-07 | -1.35664E-09 | 2.50436E-11 |
| 13 | 0 | 2.4954E-05 | -2.20102E-07 | 7.40066E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 55.4 | mm | 0.222 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 101.55 | mm | 0.406 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
