# Camera lens, 6 elements

- lens: US11686920B2/table-4
- source: US11686920B2
- example: Table 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens system".
It has 6 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 3.203 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.928 | 0.44 | 1.7725 / 49.62 | element 1 |
| 2 | 2.144 | 1.992 | air |  |
| 3 | 6.165 | 0.973 | 1.6612 / 20.35 | element 2, asphere |
| 4 | 6.799 | 0.357 | air | asphere |
| 5 | infinity | -0.107 | air | stop |
| 6 | 8.707 | 1.559 | 1.755 / 52.3 | element 3 |
| 7 | -3.864 | 1.302 | air |  |
| 8 | 17.83 | 0.868 | 1.5348 / 55.72 | element 4, asphere |
| 9 | -11.668 | 0.147 | air | asphere |
| 10 | -8.12 | 0.43 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 5.421 | 0.368 | air | asphere |
| 12 | 3.671 | 1.547 | 1.5348 / 55.72 | element 6, asphere |
| 13 | -10.687 | 0.5 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 2.675 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 17 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1.91777 | -2.01E-03 | -6.7E-04 | 4.3E-05 |
| 4 | 0.92986 | 9.43E-04 | -4.2E-04 | 4.2E-05 |
| 8 | -54.8172 | -1.95E-03 | 5.45E-04 | -1.9E-05 |
| 9 | 22.54924 | -9.36E-03 | 1.3E-04 | 3.9E-05 |
| 10 | 6.951181 | -2.04E-03 | -1.57E-03 | 0 |
| 11 | -25.8172 | 5.009E-03 | -8.2E-05 | -3.6E-05 |
| 12 | -8.66933 | -3.72E-03 | 8.58E-04 | -3.1E-05 |
| 13 | 1.441256 | -2.11E-03 | -3.7E-04 | 6.6E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.15 | mm | 0.064 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.203 mm follows from the table.
