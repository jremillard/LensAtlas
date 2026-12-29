# Zoom lens, 11 elements, 28.8 to 101.37 mm, f/4.6 to 9.4

- lens: US5523888A/example-12
- source: US5523888A
- example: Example 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.37
- f_number: 4.6 to 9.4
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.37 mm at f/4.6 to 9.4, with a half field of 36.9 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | 36.9 | 11.14 | 1.05 | 9.05 | 7.507625 |
| 2 | 54.03 | not given | not given | 8.25 | 4.32 | 3.33 | 26.728852 |
| 3 | 101.37 | 9.4 | 12.05 | 0.81 | 7.17 | 0.82 | 54.551375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -573.58 | 2.2 | 1.5927 / 35.3 | element 1 |
| 2 | -52.1 | 0.8 | air |  |
| 3 | -33.07 | 1.2 | 1.8348 / 42.7 | element 2 |
| 4 | 29.9 | 2.5 | 1.84665 / 23.8 | element 3 |
| 5 | 959.06 | d5 | air |  |
| 6 | 18.95 | 0.9 | 1.84665 / 23.8 | element 4 |
| 7 | 13.05 | 3.8 | 1.48749 / 70.2 | element 5 |
| 8 | -30.77 | d8 | air |  |
| 9 | infinity | 3.43 | air | stop |
| 10 | -23.97 | 1.13 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -81.04 | 0.37 | air |  |
| 12 | -43.64 | 6.83 | 1.69679 / 55.5 | element 7 |
| 13 | -12.52 | 0.2 | air |  |
| 14 | -19.81 | 2.5 | 1.58312 / 59.4 | element 8, asphere |
| 15 | -16.6 | d15 | air |  |
| 16 | -30.85 | 2.7 | 1.8081 / 22.5 | element 9 |
| 17 | -19.09 | 1.18 | air |  |
| 18 | -31.69 | 1.3 | 1.77249 / 49.6 | element 10 |
| 19 | -98.62 | 3.84 | air |  |
| 20 | -16.03 | 1.5 | 1.77249 / 49.6 | element 11 |
| 21 | 142.27 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.913 | -1.102E-04 | -9.315E-07 | -7.563E-09 |
| 14 | 1.189 | 2.333E-05 | 2.482E-07 | 4.317E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 54.03 | mm | 0.216 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 101.37 | mm | 0.405 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
