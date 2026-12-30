# Zoom lens, 7 elements, 38.7 to 103 mm, f/4.6 to 9.3

- lens: US5398135A/embodiment-8
- source: US5398135A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 103
- f_number: 4.6 to 9.3
- half_field_deg: 28.9 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 2 aspheric
surfaces. The focal length is 38.7 to 103 mm at f/4.6 to 9.3, with a half field of 28.9 to 11.9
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
| 1 | 38.7 | 4.6 | 28.9 | 14.56 | 7.702893 |
| 2 | 62.9 | not given | not given | 7.92 | 29.67726 |
| 3 | 103 | 9.3 | 11.9 | 3.8 | 65.9672 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.13 | 2.42 | 1.53524 / 48.41 |  |
| 2 | 60.209 | 1.6 | air |  |
| 3 | -17.91 | 3.24 | 1.883 / 40.8 |  |
| 4 | 68.412 | 1.53 | air |  |
| 5 | 56.321 | 3.38 | 1.487 / 70.2 |  |
| 6 | -20.371 | 0.1 | air |  |
| 7 | 36.311 | 3.24 | 1.48749 / 70.44 |  |
| 8 | -20.374 | d8 | air | asphere |
| 9 | -63.725 | 2.99 | 1.55376 / 43.82 |  |
| 10 | -17.324 | 2.28 | air | asphere |
| 11 | -15.797 | 1.5 | 1.755 / 52.32 |  |
| 12 | -239.522 | 3.82 | air |  |
| 13 | -13.15 | 1.5 | 1.48749 / 70.44 |  |
| 14 | -30.996 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.806941 | 1.01904E-05 | 8.11086E-09 | 4.56499E-10 | 1.90477E-11 |
| 10 | 0.271475 | -1.00207E-05 | 2.81384E-07 | -6.01397E-09 | 3.81967E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 62.9 | mm | 0.252 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 103 | mm | 0.412 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
