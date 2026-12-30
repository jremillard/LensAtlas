# Zoom lens, 7 elements, 38.7 to 102.8 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-10
- source: US5398135A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 102.8
- f_number: 4.6 to 9.2
- half_field_deg: 29 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 3 aspheric
surfaces. The focal length is 38.7 to 102.8 mm at f/4.6 to 9.2, with a half field of 29 to 11.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent calls the conic constant K and the terms P, Q, R and S (4th, 6th, 8th and 10th order).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/10 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 38.7 | 4.6 | 29 | 13.64 | 8.196982 |
| 2 | 62.9 | not given | not given | 7.56 | 28.91361 |
| 3 | 102.8 | 9.2 | 11.9 | 3.8 | 62.96661 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.151 | 2.44 | 1.54814 / 45.82 |  |
| 2 | 78.281 | 1.5 | air |  |
| 3 | -18.453 | 1.5 | 1.883 / 40.8 |  |
| 4 | 70.953 | 1.4 | air |  |
| 5 | 35.984 | 3.12 | 1.49831 / 65.13 |  |
| 6 | -25.897 | 1.42 | air |  |
| 7 | 47.279 | 3.09 | 1.497 / 81.61 |  |
| 8 | -18.029 | d8 | air | asphere |
| 9 | -64.626 | 3.38 | 1.54072 / 47.2 | asphere |
| 10 | -16.167 | 1.65 | air | asphere |
| 11 | -13.2 | 1.5 | 1.755 / 52.32 |  |
| 12 | -39.102 | 3.06 | air |  |
| 13 | -12.13 | 1.5 | 1.497 / 81.61 |  |
| 14 | -57.668 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.965458 | 1.31248E-05 | 1.8698E-08 | -1.66458E-09 | 6.14529E-11 |
| 9 | -120.45816 | 2.01674E-05 | 2.22357E-07 | 8.78361E-09 | -6.15904E-11 |
| 10 | -0.239028 | 8.17941E-06 | 1.57832E-07 | -6.02458E-09 | 7.25106E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 62.9 | mm | 0.252 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 102.8 | mm | 0.411 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
