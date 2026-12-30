# Camera lens, 3 elements, 53.63 mm

- lens: US6028713A/embodiment-3
- source: US6028713A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.63
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Compact lens". It has 3 elements and
3 aspheric surfaces. The focal length is 53.63 mm.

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
| 1 | -14.5523 | 1.175 | 1.58364 / 30.3 | element 1, asphere |
| 2 | -59.1405 | 1.3528 | air | asphere |
| 3 | 10.3109 | 2.6633 | 1.49023 / 57.6 | element 2 |
| 4 | -29.0837 | 11.2063 | air | asphere |
| 5 | -6.2044 | 1.598 | 1.49023 / 57.6 | element 3 |
| 6 | -10.7541 | 32.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.27209 | 5.4107E-05 | 5.1019E-09 | 5.8331E-14 | 5.7318E-19 |
| 2 | -0.70815 | 2.2533E-04 | -8.6269E-10 | -2.4183E-14 | -2.9223E-19 |
| 4 | -1.16587 | 5.308E-05 | 2.839E-09 | 1.4069E-14 | 6.1996E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.63 | mm | 0.215 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 32.88 | mm | 0.32178 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
