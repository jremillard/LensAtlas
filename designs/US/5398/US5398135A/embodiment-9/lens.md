# Zoom lens, 7 elements, 38.7 to 102.9 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-9
- source: US5398135A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 102.9
- f_number: 4.6 to 9.2
- half_field_deg: 28.9 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with 2 aspheric
surfaces. The focal length is 38.7 to 102.9 mm at f/4.6 to 9.2, with a half field of 28.9 to 11.9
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
| 1 | 38.7 | 4.6 | 28.9 | 14.73 | 7.572016 |
| 2 | 62.9 | not given | not given | 7.98 | 29.54347 |
| 3 | 102.9 | 9.2 | 11.9 | 3.8 | 65.74668 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.424 | 2.43 | 1.54814 / 45.82 |  |
| 2 | 81.604 | 1.46 | air |  |
| 3 | -18.83 | 1.5 | 1.883 / 40.8 |  |
| 4 | 60.555 | 1.69 | air |  |
| 5 | 44.345 | 4.95 | 1.49831 / 65.13 |  |
| 6 | -23.875 | 0.32 | air |  |
| 7 | 43.193 | 3.15 | 1.497 / 81.61 |  |
| 8 | -19.959 | d8 | air | asphere |
| 9 | -74.313 | 3.07 | 1.54072 / 47.2 |  |
| 10 | -17.417 | 2.1 | air | asphere |
| 11 | -16.769 | 1.5 | 1.755 / 52.32 |  |
| 12 | -424.651 | 4.04 | air |  |
| 13 | -12.849 | 1.5 | 1.497 / 81.61 |  |
| 14 | -31.168 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.763827 | 9.74224E-06 | 2.78555E-08 | 3.93125E-10 | 1.52109E-11 |
| 10 | 0.226492 | -7.96697E-06 | 1.71023E-07 | -4.0419E-09 | 2.47754E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 62.9 | mm | 0.252 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 102.9 | mm | 0.412 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
