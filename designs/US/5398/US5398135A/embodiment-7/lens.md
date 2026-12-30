# Zoom lens, 7 elements, 38.7 to 103 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-7
- source: US5398135A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 103
- f_number: 4.6 to 9.2
- half_field_deg: 28.9 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 2 aspheric
surfaces. The focal length is 38.7 to 103 mm at f/4.6 to 9.2, with a half field of 28.9 to 11.9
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
| 1 | 38.7 | 4.6 | 28.9 | 15 | 7.5656 |
| 2 | 63 | not given | not given | 8.08 | 29.62438 |
| 3 | 103 | 9.2 | 11.9 | 3.8 | 65.94133 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 2.37 | 1.54814 / 45.82 |  |
| 2 | 59.494 | 1.56 | air |  |
| 3 | -18.984 | 2.31 | 1.883 / 40.8 |  |
| 4 | 78.442 | 1.98 | air |  |
| 5 | 80.501 | 2.89 | 1.49831 / 65.13 |  |
| 6 | -24.731 | 1.05 | air |  |
| 7 | 34.596 | 3.34 | 1.497 / 81.61 |  |
| 8 | -19.303 | d8 | air | asphere |
| 9 | -61.429 | 2.99 | 1.54072 / 47.2 |  |
| 10 | -17.536 | 2.26 | air | asphere |
| 11 | -17.571 | 1.5 | 1.755 / 52.32 |  |
| 12 | -223.793 | 3.88 | air |  |
| 13 | -13.226 | 1.5 | 1.497 / 81.61 |  |
| 14 | -36.391 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.738187 | 9.32458E-06 | 1.95618E-08 | -2.51103E-10 | 2.16283E-11 |
| 10 | 0.154863 | -6.17083E-06 | 1.72522E-07 | -2.64494E-09 | 1.08389E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 103 | mm | 0.412 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
