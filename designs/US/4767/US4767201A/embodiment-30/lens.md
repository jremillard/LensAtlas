# Camera lens, 5 elements, 100 mm, f/4

- lens: US4767201A/embodiment-30
- source: US4767201A
- example: Embodiment 30 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 5
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 34.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.445 | 5.71 | 1.51633 / 64.1 | element 1 |
| 2 | 44.023 | 2.86 | air |  |
| 3 | -79.101 | 1.43 | 1.80518 / 25.4 | element 2 |
| 4 | 87.924 | 4.82 | air |  |
| 5 | 49.782 | 2.68 | 1.492 / 55 | element 3, asphere |
| 6 | 80.35 | 0.33 | air |  |
| 7 | 64.774 | 5 | 1.62004 / 36.3 | element 4 |
| 8 | -63.214 | 12.52 | air |  |
| 9 | -14.116 | 2.28 | 1.492 / 55 | element 5, asphere |
| 10 | -66.805 | 54.11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 5 | 0.0670402 | 1.67251E-03 | -1.52668E-06 | 6.66687E-09 | -1.89122E-12 | -5.57504E-16 |
| 9 | -0.392918 | 2.29154E-03 | -1.52542E-05 | -8.7094E-09 | -4.69354E-12 | -1.00014E-15 |
| 10 | -0.697485 | -7.07438E-03 | -5.37757E-06 | 2.2813E-08 | 1.49788E-12 | -4.8233E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 30 in text.md |
| bf | paraxial focus from the last surface |  | 54.11 | mm | 0.6 | printed | Embodiment 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
