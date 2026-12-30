# Zoom lens, 7 elements, 38.7 to 102.9 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-4
- source: US5398135A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 102.9
- f_number: 4.6 to 9.2
- half_field_deg: 28.8 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 1 aspheric
surface. The focal length is 38.7 to 102.9 mm at f/4.6 to 9.2, with a half field of 28.8 to 11.9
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
| 1 | 38.7 | 4.6 | 28.8 | 15.83 | 6.9942 |
| 2 | 62.9 | not given | not given | 8.4 | 29.37511 |
| 3 | 102.9 | 9.2 | 11.9 | 3.8 | 66.23219 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.437 | 2.64 | 1.53614 / 48.16 |  |
| 2 | 216.271 | 1.13 | air |  |
| 3 | -22.663 | 1.5 | 1.87128 / 41.52 |  |
| 4 | 67.208 | 2.66 | air |  |
| 5 | -127.516 | 5 | 1.49045 / 67.82 |  |
| 6 | -26.004 | 0.1 | air |  |
| 7 | 27.374 | 3.44 | 1.456 / 90.31 |  |
| 8 | -20.23 | d8 | air | asphere |
| 9 | -60.741 | 3.17 | 1.53957 / 47.23 |  |
| 10 | -17.015 | 2.23 | air |  |
| 11 | -17.037 | 1.5 | 1.755 / 52.3 |  |
| 12 | -199.524 | 3.87 | air |  |
| 13 | -14.25 | 1.5 | 1.456 / 90.31 |  |
| 14 | -45.566 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.674107 | 8.47055E-06 | 4.80354E-08 | -7.79053E-10 | 2.88322E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 62.9 | mm | 0.252 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102.9 | mm | 0.412 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
