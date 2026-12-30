# Zoom lens, 10 elements, 1 to 10.12 mm, f/1.85 to 2.25

- lens: US5754346A/example-20
- source: US5754346A
- example: Example 20, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10.12
- f_number: 1.85 to 2.25
- half_field_deg: 32.1 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 10.12 mm at f/1.85 to 2.25, with a half field of 32.1 to 3.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 32.1 | 0.17 | 3.31 | 1.23 | 1.017227 |
| 2 | 4.71 | not given | not given | 2.6 | 0.47 | 0.5 | 2.163065 |
| 3 | 10.12 | 2.25 | 3.55 | 3.65 | 0.2 | 1.07 | 0.804607 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.207 | 0.251 | 1.84666 / 23.8 | element 1 |
| 2 | 5.424 | 0.188 | air |  |
| 3 | 6.575 | 0.816 | 1.6968 / 55.5 | element 2, asphere |
| 4 | -37.145 | 0.041 | air |  |
| 5 | 3.934 | 0.816 | 1.6968 / 55.5 | element 3 |
| 6 | 16.731 | d6 | air |  |
| 7 | 13.143 | 0.167 | 1.7725 / 49.6 | element 4 |
| 8 | 1.136 | 0.565 | air |  |
| 9 | -2.681 | 0.146 | 1.72 / 50.3 | element 5 |
| 10 | 2.294 | 0.209 | air |  |
| 11 | 2.751 | 0.46 | 1.84666 / 23.8 | element 6 |
| 12 | -36.774 | d12 | air |  |
| 13 | infinity | 0.313 | air | stop |
| 14 | 12.062 | 0.627 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -2.907 | d15 | air |  |
| 16 | 9.259 | 0.167 | 1.84666 / 23.8 | element 8 |
| 17 | 2.282 | 0.711 | 1.51633 / 64.2 | element 9 |
| 18 | -3.868 | 0.209 | air |  |
| 19 | -22.883 | 0.502 | 1.48749 / 70.2 | element 10 |
| 20 | -2.818 | 1.046 | air |  |
| 21 | infinity | 1.046 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.123 | 9.955E-05 | -4.822E-06 | -5.351E-07 | 1.27E-07 |
| 14 | 0 | -2.005E-02 | -5.591E-04 | -1.411E-04 | -2.101E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 20 in text.md |
| f_2 | focal length | position 2 | 4.71 | mm | 0.0188 | printed | lens table of Example 20 in text.md |
| f_3 | focal length | position 3 | 10.12 | mm | 0.0405 | printed | lens table of Example 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponents of K, D-01 and D-09, stand on lines of their own in the text of the patent.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
