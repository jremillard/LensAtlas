# Zoom lens, 7 elements, 39 to 101.7 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-11
- source: US5398135A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 101.7
- f_number: 4.6 to 9.2
- half_field_deg: 28.7 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 3 aspheric
surfaces. The focal length is 39 to 101.7 mm at f/4.6 to 9.2, with a half field of 28.7 to 12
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
| 1 | 39 | 4.6 | 28.7 | 12.52 | 9.039733 |
| 2 | 63 | not given | not given | 7.13 | 29.09309 |
| 3 | 101.7 | 9.2 | 12 | 3.8 | 61.41963 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.188 | 2.24 | 1.5231 / 50.95 |  |
| 2 | 97.366 | 1.2 | air |  |
| 3 | -17.041 | 2.17 | 1.883 / 40.8 |  |
| 4 | 44.952 | 0.1 | air |  |
| 5 | 30.832 | 3.75 | 1.5263 / 51.05 |  |
| 6 | -23.87 | 1.25 | air |  |
| 7 | 35.188 | 3.3 | 1.497 / 81.61 |  |
| 8 | -16.612 | d8 | air | asphere |
| 9 | -95.812 | 5.04 | 1.53172 / 48.84 | asphere |
| 10 | -15.856 | 1.31 | air | asphere |
| 11 | -10.791 | 1.5 | 1.6968 / 55.46 |  |
| 12 | -30.956 | 2.58 | air |  |
| 13 | -12.502 | 1.5 | 1.497 / 81.61 |  |
| 14 | -80.21 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.822497 | 1.02437E-05 | -4.52117E-09 | 7.21944E-10 | 1.28617E-11 |
| 9 | -328.19672 | 5.22697E-05 | 5.86355E-07 | 3.3818E-09 | 4.38237E-11 |
| 10 | 0.002008 | -1.06276E-06 | 1.07564E-07 | -1.07332E-08 | 1.33536E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 101.7 | mm | 0.407 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
