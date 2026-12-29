# Zoom lens, 11 elements, 36.13 to 130.6 mm, f/3.6 to 8.1

- lens: US5289317A/example-1
- source: US5289317A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.13 to 130.6
- f_number: 3.6 to 8.1
- half_field_deg: 30.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements and
one aspheric surface. The focal length is 36.13 to 130.6 mm at f/3.6 to 8.1, with a half field of
30.9 to 9.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 36.13 | 3.6 | 30.9 | 23.11 | 8.85 | 12.812737 |
| 2 | 76.09 | not given | not given | 7.46 | 4.17 | 40.459496 |
| 3 | 130.6 | 8.1 | 9.4 | 1.58 | 1.19 | 78.30805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.24 | 1.3 | 1.816 / 46.6 | element 1 |
| 2 | 33.31 | 4 | air |  |
| 3 | -166.93 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 37.25 | 0.15 | air |  |
| 5 | 20.78 | 3.3 | 1.64769 / 33.8 | element 3, asphere |
| 6 | 65.32 | d6 | air |  |
| 7 | 191.31 | 2.4 | 1.497 / 81.6 | element 4 |
| 8 | -40.65 | 0.15 | air |  |
| 9 | 39.53 | 1.83 | 1.497 / 81.6 | element 5 |
| 10 | 123.79 | 0.15 | air |  |
| 11 | 13.99 | 4 | 1.497 / 81.6 | element 6 |
| 12 | 152.76 | 2.5 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -48.19 | 2.04 | 1.834 / 37.2 | element 7 |
| 15 | 15.76 | 1 | air |  |
| 16 | 28.18 | 3 | 1.56732 / 42.8 | element 8 |
| 17 | -25.02 | d17 | air |  |
| 18 | -27.86 | 2.7 | 1.64769 / 33.8 | element 9 |
| 19 | -16.28 | 3.72 | air |  |
| 20 | -15.12 | 1.2 | 1.804 / 46.6 | element 10 |
| 21 | -26.35 | 2.53 | air |  |
| 22 | -16.27 | 1.2 | 1.6968 / 55.5 | element 11 |
| 23 | -32.5 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.77632E-05 | -2.92211E-08 | -5.46454E-11 | 1.79023E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.13 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 76.09 | mm | 0.304 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 130.6 | mm | 0.522 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
