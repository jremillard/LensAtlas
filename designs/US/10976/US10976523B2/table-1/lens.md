# Camera lens, 7 elements

- lens: US10976523B2/table-1
- source: US10976523B2
- example: Table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly". It
has 7 elements with spherical surfaces only. The patent prints no focal length; the table gives 3.997 mm, with a half field of
39.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.10105 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8964 | 0.6777 | 1.55 / 56.1 | element 1, conic |
| 2 | 5.0816 | 0.1 | air | conic |
| 3 | 9.5706 | 0.2013 | 1.67 / 20.4 | element 2, conic |
| 4 | 3.3512 | 0.2021 | air | conic |
| 5 | 2.0219 | 0.4382 | 1.55 / 56.1 | element 3, conic |
| 6 | 6.9822 | 0.5378 | air | conic |
| 7 | -5.0548 | 0.2043 | 1.65 / 23.5 | element 4, conic |
| 8 | -9.367 | 0.1006 | air | conic |
| 9 | 5.3798 | 0.4553 | 1.55 / 56.1 | element 5, conic |
| 10 | 3.925 | 0.2032 | air | conic |
| 11 | 3.1807 | 0.6092 | 1.65 / 23.5 | element 6, conic |
| 12 | -5.0886 | 0.2519 | air | conic |
| 13 | -2.7564 | 0.2 | 1.54 / 55.7 | element 7, conic |
| 14 | 2.6278 | 0.7719 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.0651 |
| 2 | 2.6313 |
| 3 | -99 |
| 4 | 0.1003 |
| 5 | -1.0517 |
| 6 | 16.9241 |
| 7 | 12.7776 |
| 8 | 36.5439 |
| 9 | 5.9487 |
| 10 | -98.5346 |
| 11 | -23.5967 |
| 12 | -12.5163 |
| 13 | -0.0471 |
| 14 | -31.1087 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.7719 | mm | 0.08 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.997 mm follows from the table.
