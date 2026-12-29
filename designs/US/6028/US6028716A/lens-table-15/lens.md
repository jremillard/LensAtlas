# Zoom lens, 11 elements, 28.83 to 101.02 mm, f/4 to 8.75

- lens: US6028716A/lens-table-15
- source: US6028716A
- example: Lens table 15, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.83 to 101.02
- f_number: 4 to 8.75
- half_field_deg: 36.9 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.83 to 101.02 mm at f/4 to 8.75, with a half field of 36.9 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.83 | 4 | 36.9 | 1.54 | 11.51 | 4.67 | 1.06 | 10.66 | 6.965295 |
| 2 | 53.97 | not given | not given | 1.78 | 7.09 | 7.19 | 2.92 | 3.65 | 29.257893 |
| 3 | 101.02 | 8.75 | 12.1 | 3.05 | 0.8 | 8.85 | 4.42 | 0.79 | 61.617838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.55 | 2.4 | 1.84665 / 23.8 | element 1 |
| 2 | -704.82 | d2 | air |  |
| 3 | -79.39 | 1.2 | 1.77249 / 49.6 | element 2 |
| 4 | 27.29 | d4 | air |  |
| 5 | 14.31 | 0.9 | 1.84665 / 23.8 | element 3 |
| 6 | 13.95 | 3.5 | 1.51822 / 59 | element 4 |
| 7 | -22.52 | 0.9 | 1.84665 / 23.8 | element 5 |
| 8 | -40.19 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -17.92 | 2.85 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -109.72 | d11 | air |  |
| 12 | 264.84 | 1.1 | 1.84665 / 23.8 | element 7 |
| 13 | 46.19 | 4.5 | 1.80439 / 39.6 | element 8 |
| 14 | -15.33 | d14 | air | asphere |
| 15 | -25.1 | 2.5 | 1.80518 / 25.4 | element 9 |
| 16 | -17.84 | 1.21 | air |  |
| 17 | -17.91 | 1.3 | 1.69679 / 55.5 | element 10 |
| 18 | -68.84 | 2.13 | air |  |
| 19 | -29.26 | 1.4 | 1.77249 / 49.6 | element 11 |
| 20 | -308.12 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.217 | -1.416E-05 | -1.354E-07 | 3.585E-09 |
| 14 | -2.913 | -8.592E-05 | 1.831E-07 | -2.68E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.83 | mm | 0.115 | printed | lens table of Lens table 15 in text.md |
| f_2 | focal length | position 2 | 53.97 | mm | 0.216 | printed | lens table of Lens table 15 in text.md |
| f_3 | focal length | position 3 | 101.02 | mm | 0.404 | printed | lens table of Lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
