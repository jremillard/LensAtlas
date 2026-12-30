# Zoom lens, 7 elements, 38.7 to 103.2 mm, f/4.6 to 9.3

- lens: US5398135A/embodiment-5
- source: US5398135A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 103.2
- f_number: 4.6 to 9.3
- half_field_deg: 28.8 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 1 aspheric
surface. The focal length is 38.7 to 103.2 mm at f/4.6 to 9.3, with a half field of 28.8 to 11.9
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
| 1 | 38.7 | 4.6 | 28.8 | 16.01 | 7.803514 |
| 2 | 63.1 | not given | not given | 8.47 | 31.38478 |
| 3 | 103.2 | 9.3 | 11.9 | 3.8 | 70.2882 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.435 | 2.29 | 1.56185 / 42.16 |  |
| 2 | 47.865 | 1.66 | air |  |
| 3 | -18.087 | 1.5 | 1.883 / 40.8 |  |
| 4 | 72.955 | 1.27 | air |  |
| 5 | 105.987 | 5 | 1.49336 / 77.1 |  |
| 6 | -20.603 | 0.1 | air |  |
| 7 | 31.127 | 3.4 | 1.48749 / 70.44 |  |
| 8 | -20.446 | d8 | air | asphere |
| 9 | -49.361 | 3.08 | 1.54607 / 45.58 |  |
| 10 | -16.593 | 2.41 | air |  |
| 11 | -15.94 | 1.5 | 1.755 / 52.3 |  |
| 12 | -128.425 | 3.39 | air |  |
| 13 | -15.217 | 1.5 | 1.48749 / 70.44 |  |
| 14 | -38.014 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.661857 | 8.04694E-06 | 7.08563E-10 | 5.43693E-10 | 1.44455E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 103.2 | mm | 0.413 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
