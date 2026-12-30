# Camera lens, 7 elements

- lens: US12461338B2/table-3
- source: US12461338B2
- example: Table 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and one aspheric surface. The patent prints no focal length; the table gives 1.99 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.509 | 0.901 | 1.773 / 49.6 | element 1 |
| 2 | 4.71 | 2.579 | air |  |
| 3 | 21.005 | 0.75 | 1.744 / 44.9 | element 2 |
| 4 | 3.483 | 2.901 | air |  |
| 5 | -5.561 | 2.137 | 1.487 / 70.4 | element 3 |
| 6 | -8.948 | 0.2 | air |  |
| 7 | 6.861 | 2.7 | 1.808 / 22.8 | element 4 |
| 8 | -40.197 | 1.92 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.956 | 1.727 | 1.744 / 44.9 | element 5 |
| 11 | -3.807 | 0 | air |  |
| 12 | -3.807 | 0.7 | 1.986 / 16.5 | element 6 |
| 13 | 62.535 | 1.743 | air |  |
| 14 | 6.301 | 1.497 | 1.751 / 32.8 | element 7, asphere |
| 15 | -176.789 | 0.209 | air | conic |
| 16 | infinity | 0.8 | 1.517 / 64.2 |  |
| 17 | infinity | 2.737 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 |
|---|---|---|---|---|
| 14 | -8.804 | 1.938E-03 | -1.807E-04 | 1.49E-06 |
| 15 | -99 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 2.737 | mm | 0.04 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.99 mm follows from the table.
