# Zoom lens, 7 elements, 28.98 to 101.4 mm, f/4.6 to 8.5

- lens: US5587840A/example-2
- source: US5587840A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 101.4
- f_number: 4.6 to 8.5
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.98 to 101.4 mm at f/4.6 to 8.5, with a half field of 36.75 to 12.05
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 28.98 | 4.6 | 36.75 | 0.5 | 3.21 | 11.27 | 6.366316 |
| 2 | 59.93 | not given | not given | 6.31 | 11 | 5.35 | 25.219402 |
| 3 | 101.4 | 8.5 | 12.05 | 12.65 | 14.85 | 2.5 | 49.802076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.322 | 3.31 | 1.48749 / 70.2 | element 1 |
| 2 | -35.736 | 0.1 | air |  |
| 3 | -35.369 | 1.2 | 1.846659 / 23.8 | element 2 |
| 4 | -187.016 | d4 | air |  |
| 5 | 14.14 | 2.56 | 1.728249 / 28.5 | element 3 |
| 6 | 21.479 | d6 | air |  |
| 7 | infinity | 2 | air | stop |
| 8 | -11.105 | 1 | 1.834 / 37.2 | element 4 |
| 9 | -24.658 | 0.33 | air |  |
| 10 | 32.741 | 3.53 | 1.48749 / 70.2 | element 5 |
| 11 | -19.784 | 0.1 | air |  |
| 12 | 4117.875 | 3.5 | 1.583126 / 59.4 | element 6 |
| 13 | -15.006 | d13 | air | asphere |
| 14 | -10.313 | 1.5 | 1.66532 / 55.4 | element 7, asphere |
| 15 | -4730.409 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.04508 | 1.01667E-05 | 4.23318E-07 | 2.75211E-09 | 5.55459E-11 |
| 14 | -0.341051 | 1.46581E-04 | 5.44786E-07 | -6.67978E-09 | 3.60238E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 59.93 | mm | 0.24 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.4 | mm | 0.406 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
