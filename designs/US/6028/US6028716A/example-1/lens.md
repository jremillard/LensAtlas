# Zoom lens, 9 elements, 28.84 to 101.45 mm, f/3.5 to 9

- lens: US6028716A/example-1
- source: US6028716A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.45
- f_number: 3.5 to 9
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 3 aspheric
surfaces. The focal length is 28.84 to 101.45 mm at f/3.5 to 9, with a half field of 36.9 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.5 | 36.9 | 9 | 1 | 2.27 | 14.06 | 7.401927 |
| 2 | 53.1 | not given | not given | 14.18 | 6.08 | 4.78 | 4.2 | 33.763897 |
| 3 | 101.45 | 9 | 12.05 | 0.8 | 8.04 | 9.15 | 0.95 | 67.97365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -129.95 | 1.3 | 1.48749 / 70.2 | element 1 |
| 2 | 29.51 | 1.99 | air |  |
| 3 | 29.12 | 2.2 | 1.84666 / 23.8 | element 2 |
| 4 | 39.39 | d4 | air |  |
| 5 | 14 | 1.1 | 1.84666 / 23.8 | element 3 |
| 6 | 11.92 | 3 | 1.48749 / 70.2 | element 4 |
| 7 | -234.68 | d7 | air |  |
| 8 | infinity | 2.5 | air | stop |
| 9 | -19.7 | 1.5 | 1.6932 / 33.7 | element 5, asphere |
| 10 | -21.42 | 2 | 1.84666 / 23.8 | element 6 |
| 11 | -62.22 | d11 | air |  |
| 12 | 25202.75 | 4.1 | 1.7725 / 49.6 | element 7 |
| 13 | -15.62 | d13 | air | asphere |
| 14 | -18.26 | 1.5 | 1.6968 / 55.5 | element 8, asphere |
| 15 | 73.66 | 2.3 | 1.84666 / 23.8 | element 9 |
| 16 | 218.48 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 5.081 | 2.434E-06 | 6.462E-07 |
| 13 | -2.521 | -5.677E-05 | 1.319E-07 |
| 14 | 0.4719 | 2.78E-05 | 8.034E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 53.1 | mm | 0.212 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.45 | mm | 0.406 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
