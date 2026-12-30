# Camera lens, 7 elements

- lens: US11029501B2/table-22
- source: US11029501B2
- example: Table 22, in text.md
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
elements with spherical surfaces only. The patent prints no focal length; the table gives 3.923 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0567 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5946 | 0.6255 | 1.55 / 56.1 | element 1, conic |
| 2 | 5.711 | 0.1134 | air | conic |
| 3 | 4.6745 | 0.23 | 1.67 / 20.4 | element 2, conic |
| 4 | 2.5782 | 0.196 | air | conic |
| 5 | 4.5293 | 0.228 | 1.54 / 56 | element 3, conic |
| 6 | 14.3036 | 0.1914 | air | conic |
| 7 | -89.6703 | 0.1692 | 1.55 / 56.1 | element 4, conic |
| 8 | 64.996 | 0.25 | air | conic |
| 9 | 11.4336 | 0.34 | 1.67 / 20.4 | element 5, conic |
| 10 | 8.1181 | 0.2793 | air | conic |
| 11 | 6.9806 | 0.5 | 1.55 / 56.1 | element 6, conic |
| 12 | -2.6606 | 0.146 | air | conic |
| 13 | 55.5072 | 0.56 | 1.54 / 55.8 | element 7, conic |
| 14 | 1.3011 | 0.2649 | air | conic |
| 15 | infinity | 0.3164 | 1.52 / 64.2 |  |
| 16 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.1675 |
| 2 | 0.03 |
| 3 | -18.6399 |
| 4 | -2.33 |
| 5 | -20.7558 |
| 6 | -99 |
| 7 | 99 |
| 8 | -99 |
| 9 | -92.2254 |
| 10 | -80.1729 |
| 11 | 14.3463 |
| 12 | -25.1831 |
| 13 | 99 |
| 14 | -7.3552 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.35 | mm | 0.078 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.923 mm follows from the table.
