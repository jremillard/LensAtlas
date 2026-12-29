# Zoom lens, 7 elements, 28.99 to 102.07 mm, f/4.95 to 9

- lens: US5587840A/example-9
- source: US5587840A
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.99 to 102.07
- f_number: 4.95 to 9
- half_field_deg: 36.75 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.99 to 102.07 mm at f/4.95 to 9, with a half field of 36.75 to 11.95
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

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.99 | 4.95 | 36.75 | 0.5 | 3.23 | 3.17 | 11.12 | 6.056141 |
| 2 | 56.26 | not given | not given | 7.17 | 4.64 | 8.49 | 5.8 | 22.989274 |
| 3 | 102.07 | 9 | 11.95 | 16.27 | 7.33 | 11.77 | 2.52 | 48.439822 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.084 | 3.31 | 1.48749 / 70.2 | element 1 |
| 2 | -35.781 | 0.1 | air |  |
| 3 | -34.579 | 1.25 | 1.846659 / 23.8 | element 2 |
| 4 | -129.114 | d4 | air |  |
| 5 | 15.101 | 2.56 | 1.728249 / 28.5 | element 3 |
| 6 | 22.704 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -10.421 | 1.13 | 1.834 / 37.2 | element 4 |
| 9 | -19.995 | 0.38 | air |  |
| 10 | 46.535 | 3.26 | 1.48749 / 70.2 | element 5 |
| 11 | -18.39 | 0.13 | air |  |
| 12 | 260.225 | 4.01 | 1.583126 / 59.4 | element 6 |
| 13 | -15.684 | d13 | air | asphere |
| 14 | -11.34 | 2.01 | 1.743198 / 49.3 | element 7, asphere |
| 15 | -1674.919 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -2.62091 | -8.67956E-06 | 7.1359E-07 | -5.15005E-09 | -2.20112E-13 |
| 14 | -0.707946 | 6.80725E-05 | 4.83876E-07 | -5.73541E-09 | 1.484E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.99 | mm | 0.116 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 56.26 | mm | 0.225 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 102.07 | mm | 0.408 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
