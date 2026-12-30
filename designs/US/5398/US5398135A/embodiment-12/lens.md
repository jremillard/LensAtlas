# Zoom lens, 7 elements, 38.7 to 103.2 mm, f/4.6 to 9.3

- lens: US5398135A/embodiment-12
- source: US5398135A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 103.2
- f_number: 4.6 to 9.3
- half_field_deg: 28.8 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 3 aspheric
surfaces. The focal length is 38.7 to 103.2 mm at f/4.6 to 9.3, with a half field of 28.8 to 11.8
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
| 1 | 38.7 | 4.6 | 28.8 | 13.42 | 8.538273 |
| 2 | 63.1 | not given | not given | 7.47 | 29.30743 |
| 3 | 103.2 | 9.3 | 11.8 | 3.8 | 63.4568 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.697 | 2.43 | 1.54814 / 45.82 |  |
| 2 | 91.824 | 1.48 | air |  |
| 3 | -17.979 | 1.5 | 1.883 / 40.8 |  |
| 4 | 82.965 | 1.21 | air |  |
| 5 | 38.308 | 3.43 | 1.49831 / 65.13 |  |
| 6 | -26.287 | 1.06 | air |  |
| 7 | 47.224 | 3.14 | 1.497 / 81.61 |  |
| 8 | -17.474 | d8 | air | asphere |
| 9 | -68.836 | 3.82 | 1.54072 / 47.2 | asphere |
| 10 | -16.286 | 1.56 | air | asphere |
| 11 | -12.227 | 1.5 | 1.755 / 52.32 |  |
| 12 | -30.337 | 2.64 | air |  |
| 13 | -12.26 | 1.5 | 1.497 / 81.61 |  |
| 14 | -78.656 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.904722 | 1.1846E-05 | -2.34679E-08 | -9.14164E-10 | 5.69014E-11 |
| 9 | -171.9884 | 2.85123E-05 | 4.39322E-07 | 9.72057E-09 | -4.29254E-11 |
| 10 | -0.278111 | 1.00929E-05 | 4.48822E-08 | -4.73245E-09 | 1.07031E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 103.2 | mm | 0.413 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
