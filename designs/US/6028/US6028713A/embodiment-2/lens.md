# Camera lens, 3 elements, 42.84 mm

- lens: US6028713A/embodiment-2
- source: US6028713A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.84
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Compact lens". It has 3 elements and
3 aspheric surfaces. The focal length is 42.84 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant as one more than the usual one. K here is the usual one.

## System

- Object at infinity.
- Stop: 0.94 behind surface 4, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.7187 | 2.3498 | 1.58364 / 30.3 | element 1 |
| 2 | 186.6045 | 1.1637 | air | asphere |
| 3 | 11.7024 | 2.6633 | 1.49023 / 57.6 | element 2 |
| 4 | -17.1528 | 14.4414 | air | asphere |
| 5 | -7.0669 | 1.598 | 1.49023 / 57.6 | element 3 |
| 6 | -13.7232 | 20.88 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.00918 | 9.5398E-05 | -1.4818E-09 | -1.1395E-14 | -7.1596E-20 |
| 4 | -1.25892 | 4.2892E-05 | 9.8505E-09 | 6.6989E-14 | 3.608E-19 |
| 6 | 0.51352 | 2.5342E-05 | -6.9226E-10 | -2.3284E-14 | -5.0492E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.84 | mm | 0.171 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 20.88 | mm | 0.25704 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 is an asphere too. Only the table of the aspheric terms shows it.
- The table was read by an AI from the text of the patent and traced before it was taken.
