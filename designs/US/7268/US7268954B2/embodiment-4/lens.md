# Zoom lens, 17 elements, 17.55 to 82.48 mm, f/4 to 5.77

- lens: US7268954B2/embodiment-4
- source: US7268954B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 82.48
- f_number: 4 to 5.77
- half_field_deg: 37.85 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
using the same". It has 17 elements and 2 aspheric surfaces. The focal length is 17.55 to 82.48 mm
at f/4 to 5.77, with a half field of 37.85 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 4 | 37.85 | 2.15 | 14.25 | 4.28 | 0.8 | 8.51 | 38.068519 |
| 2 | 35 | not given | not given | 14.6 | 8.92 | 1.72 | 5.17 | 4.14 | 45.246652 |
| 3 | 82.48 | 5.77 | 9.4 | 29.74 | 2.92 | 1.74 | 8.72 | 0.59 | 50.837623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.77 | 1.4 | 1.8467 / 23.9 | element 1 |
| 2 | 47.288 | 7.75 | 1.6031 / 60.6 | element 2 |
| 3 | infinity | 0.12 | air |  |
| 4 | 42.152 | 5.6 | 1.734 / 51.5 | element 3 |
| 5 | 133.136 | d5 | air |  |
| 6 | 154.643 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 10.222 | 5.02 | air |  |
| 8 | -92.741 | 1 | 1.883 / 40.8 | element 5 |
| 9 | 26.583 | 0.15 | air |  |
| 10 | 16.82 | 5.5 | 1.8052 / 25.4 | element 6 |
| 11 | -42.034 | 0.05 | air |  |
| 12 | -39.123 | 1 | 1.804 / 46.6 | element 7 |
| 13 | 52.275 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 47.384 | 0.8 | 1.72 / 50.2 | element 8 |
| 16 | 13.423 | 2.85 | 1.4875 / 70.2 | element 9 |
| 17 | -69.538 | 0.15 | air |  |
| 18 | 22.286 | 4.3 | 1.4875 / 70.2 | element 10 |
| 19 | -11.903 | 0.9 | 1.6889 / 31.1 | element 11 |
| 20 | -18.297 | d20 | air |  |
| 21 | -64.282 | 2 | 1.8467 / 23.9 | element 12 |
| 22 | -17.706 | 0.8 | 1.762 / 40.1 | element 13 |
| 23 | 79.572 | 8.7 | air |  |
| 24 | -17.203 | 1.2 | 1.6031 / 60.6 | element 14 |
| 25 | -31.365 | d25 | air |  |
| 26 | 45.229 | 8.25 | 1.5691 / 71.3 | element 15, asphere |
| 27 | -18.758 | 2.01 | air | asphere |
| 28 | -29.881 | 3.5 | 1.5174 / 52.4 | element 16 |
| 29 | -17.406 | 2.1 | 1.7847 / 25.7 | element 17 |
| 30 | -39.632 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | 2.051 | -1.185E-05 | 5.933E-08 | -8.805E-10 | 4.935E-12 | -1.351E-14 |
| 27 | -0.1619 | 1.316E-05 | 8.793E-08 | -7.941E-10 | 3.942E-12 | -9.874E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 82.48 | mm | 0.33 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
