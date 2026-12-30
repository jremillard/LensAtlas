# Camera lens, 7 elements

- lens: US11029501B2/table-13
- source: US11029501B2
- example: Table 13, in text.md
- type: camera lens
- elements: 7
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has 7
elements with spherical surfaces only. The patent prints no focal length; the table gives 3.714 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05505 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5157 | 0.6697 | 1.55 / 56.1 | element 1, conic |
| 2 | 5.711 | 0.1101 | air | conic |
| 3 | 7.6206 | 0.23 | 1.67 / 20.4 | element 2, conic |
| 4 | 3.2957 | 0.196 | air | conic |
| 5 | 10.8073 | 0.242 | 1.54 / 56 | element 3, conic |
| 6 | -168.5487 | 0.1462 | air | conic |
| 7 | 99 | 0.18 | 1.55 / 56.1 | element 4, conic |
| 8 | -99 | 0.2 | air | conic |
| 9 | -99 | 0.2261 | 1.67 / 20.4 | element 5, conic |
| 10 | 102.5926 | 0.383 | air | conic |
| 11 | 11.3136 | 0.4502 | 1.55 / 56.1 | element 6, conic |
| 12 | -2.0281 | 0.14 | air | conic |
| 13 | 38.586 | 0.5023 | 1.54 / 55.8 | element 7, conic |
| 14 | 1.1761 | 0.2944 | air | conic |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.1573 |
| 2 | 0.03 |
| 3 | -26.7073 |
| 4 | -1.2712 |
| 5 | -98.9925 |
| 6 | -99 |
| 7 | 99 |
| 8 | 6.0311 |
| 9 | -99 |
| 10 | 99 |
| 11 | 45.9948 |
| 12 | -22.8255 |
| 13 | 99 |
| 14 | -6.6817 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.38 | mm | 0.074 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.714 mm follows from the table.
