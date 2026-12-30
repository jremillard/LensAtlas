# Zoom lens, 11 elements, 6.49 mm

- lens: US7242529B2/embodiment-4
- source: US7242529B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.49
- f_number: not given
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 5 aspheric surfaces. The focal length is 6.49 mm, with a half field of 30.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.272 | 0.7 | 1.84666 / 23.8 | element 1 |
| 2 | 9.756 | 2.08 | air |  |
| 3 | infinity | 4.8 | 2.0033 / 28.3 |  |
| 4 | infinity | 4.8 | 2.0033 / 28.3 |  |
| 5 | infinity | 0.25 | air |  |
| 6 | 18.711 | 2.2 | 1.72 / 50.2 | element 2, asphere |
| 7 | -16.235 | 0.5 | air |  |
| 8 | 49.004 | 0.55 | 1.51633 / 64.1 | element 3 |
| 9 | 14.294 | 0.89 | air |  |
| 10 | -15.084 | 0.55 | 1.7725 / 49.6 | element 4 |
| 11 | 7.718 | 1.37 | 1.84666 / 23.8 | element 5 |
| 12 | 24.681 | 11.07 | air |  |
| 13 | infinity | 0.85 | air | stop |
| 14 | 9.394 | 1.05 | 1.7432 / 49.3 | element 6, asphere |
| 15 | 16.706 | 4.66 | air |  |
| 16 | 10.243 | 2.19 | 1.61272 / 58.7 | element 7 |
| 17 | -31.854 | 0.2 | air |  |
| 18 | 6.872 | 2.82 | 1.48749 / 70.2 | element 8 |
| 19 | -15.275 | 0.55 | 1.84666 / 23.8 | element 9 |
| 20 | 8.646 | 1.74 | air |  |
| 21 | 34.317 | 1.2 | 1.5247 / 56 | element 10 |
| 22 | 10.296 | 4.12 | air | asphere |
| 23 | -27.308 | 1.93 | 1.5247 / 56 | element 11, asphere |
| 24 | -8.473 | 0.65 | air | asphere |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.2 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.790703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.72705 | -6.9361E-05 | -1.127E-07 | -9.6052E-10 | 0 |
| 14 | -0.37643 | -5.0352E-05 | 4.982E-08 | -2.7115E-08 | 0 |
| 22 | 6.3105 | 1.5612E-03 | 2.0632E-05 | 2.5957E-06 | -2.6209E-07 |
| 23 | -5 | -2.9351E-04 | -2.8128E-05 | 5.7462E-07 | 0 |
| 24 | -5 | -1.5212E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.49 | mm | 0.026 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 7, 12, 15, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
