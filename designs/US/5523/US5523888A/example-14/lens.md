# Zoom lens, 10 elements, 28.8 to 101.55 mm, f/4.6 to 9

- lens: US5523888A/example-14
- source: US5523888A
- example: Example 14, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.55
- f_number: 4.6 to 9
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 28.8 to 101.55 mm at f/4.6 to 9, with a half field of 36.9 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | 36.9 | 14.44 | 0.8 | 9.84 | 6.868045 |
| 2 | 54.08 | not given | not given | 10.4 | 3.99 | 3.56 | 27.434588 |
| 3 | 101.55 | 9 | 12.05 | 1.03 | 8.73 | 0.33 | 55.344828 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -134.92 | 1.2 | 1.77249 / 49.6 | element 1 |
| 2 | 26.1 | 1.12 | air |  |
| 3 | 31.65 | 2.8 | 1.84665 / 23.8 | element 2 |
| 4 | 185.2 | d4 | air |  |
| 5 | 19.39 | 0.9 | 1.84665 / 23.8 | element 3 |
| 6 | 13.24 | 3.5 | 1.48749 / 70.2 | element 4 |
| 7 | -40.18 | d7 | air |  |
| 8 | infinity | 2.58 | air | stop |
| 9 | -25.05 | 2.04 | 1.80518 / 25.4 | element 5, asphere |
| 10 | -105.85 | 0.32 | air |  |
| 11 | -46.68 | 6.69 | 1.63853 / 55.4 | element 6 |
| 12 | -12.71 | 0.5 | air |  |
| 13 | -19.02 | 2 | 1.49171 / 57.4 | element 7, asphere |
| 14 | -14.66 | d14 | air | asphere |
| 15 | -32.57 | 2.7 | 1.80518 / 25.4 | element 8 |
| 16 | -18.94 | 1.34 | air |  |
| 17 | -30.58 | 1.3 | 1.77249 / 49.6 | element 9 |
| 18 | -432.78 | 5.47 | air |  |
| 19 | -13.62 | 1.5 | 1.77249 / 49.6 | element 10 |
| 20 | -61.42 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 3.289 | -9.288E-05 | -5.863E-07 |
| 13 | 0.209 | 1.54E-05 | 2.439E-07 |
| 14 | -1.004117 | 7.248E-06 | 1.622E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 54.08 | mm | 0.216 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 101.55 | mm | 0.406 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
