# Camera lens, 3 elements, 19 mm

- lens: US12517419B2/table-7
- source: US12517419B2
- example: Table 7, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 3 elements and 4 aspheric surfaces. The focal length is 19 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0865 behind surface 5, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 5.513 | 2 | 1.498 / 81.6 | element 1 |
| 3 | 58.302 | 0.5 | air |  |
| 4 | 16.16 | 0.737 | 1.62 / 25.9 | element 2, asphere |
| 5 | 6.717 | 0.173 | air | asphere |
| 6 | 8.479 | 1.562 | 1.677 / 19.2 | element 3, asphere |
| 7 | 8.849 | 1 | air | asphere |
| 8 | infinity | 2.5 | 1.519 / 64.2 |  |
| 9 | infinity | 11.5 | 1.519 / 64.2 |  |
| 10 | infinity | 3 | 1.519 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.21 | 1.519 / 64.2 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 12.825 | -3E-04 | -3E-05 |
| 5 | 0.813 | 7E-04 | 2E-04 |
| 6 | 2.284 | 6E-04 | 2E-04 |
| 7 | 7.525 | 3E-04 | -8E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19 | mm | 0.076 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
