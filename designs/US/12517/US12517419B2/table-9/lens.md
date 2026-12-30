# Camera lens, 3 elements, 21 mm

- lens: US12517419B2/table-9
- source: US12517419B2
- example: Table 9, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 3 elements and 2 aspheric surfaces. The focal length is 21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 behind surface 5, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 5.433 | 2 | 1.466 / 65.8 | element 1 |
| 3 | -61.577 | 0.3 | air |  |
| 4 | 32.632 | 1.5 | 1.63 / 35.7 | element 2 |
| 5 | 12.564 | 0.3 | air |  |
| 6 | 8.968 | 1.5 | 1.646 / 23.5 | element 3, asphere |
| 7 | 5.248 | 1 | air | asphere |
| 8 | infinity | 2.5 | 1.519 / 64.2 |  |
| 9 | infinity | 11.5 | 1.519 / 64.2 |  |
| 10 | infinity | 3 | 1.519 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.21 | 1.519 / 64.2 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -3.928 | -6E-04 | -6E-05 |
| 7 | 0.849 | -1E-03 | -5E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.084 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
