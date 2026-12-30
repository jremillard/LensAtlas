# Camera lens, 6 elements

- lens: US11686920B2/table-1
- source: US11686920B2
- example: Table 1, in text.md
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
| 1 | 17.113 | 0.4 | 1.7725 / 49.62 | element 1 |
| 2 | 2.167 | 0.908 | air |  |
| 3 | 14.248 | 0.851 | 1.6612 / 20.35 | element 2, asphere |
| 4 | -17.422 | 0.962 | air | asphere |
| 5 | infinity | 0.225 | air | stop |
| 6 | -4.909 | 1.431 | 1.5345 / 55.68 | element 3, asphere |
| 7 | -3.273 | 0.1 | air | asphere |
| 8 | 6.025 | 1.574 | 1.7433 / 49.4 | element 4 |
| 9 | -7.126 | 0.238 | air |  |
| 10 | -7.873 | 0.625 | 1.6428 / 22.4 | element 5, asphere |
| 11 | 3.532 | 0.1 | air | asphere |
| 12 | 3.482 | 1.876 | 1.5345 / 55.68 | element 6, asphere |
| 13 | -6.445 | 0.5 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 3.263 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 17 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.984959 | -4.207E-03 | 3.73E-04 | -3.53E-04 | 0 |
| 4 | 18.400288 | 2.266E-03 | -1.6E-04 | 0 | 0 |
| 6 | 5.680808 | 1.5847E-02 | 1.601E-03 | -6.82E-04 | 2.39E-04 |
| 7 | 0.140001 | 6.007E-03 | -8.22E-04 | -2E-06 | 0 |
| 10 | 0.075623 | 1.234E-03 | -1.957E-03 | 2.77E-04 | -1.3E-05 |
| 11 | -0.961879 | -2.3497E-02 | 6.347E-03 | -8.85E-04 | 4.8E-05 |
| 12 | -1.913323 | -2.4659E-02 | 7.334E-03 | -9.52E-04 | 4.4E-05 |
| 13 | -11.54384 | -2.763E-03 | 5.4E-05 | 8.4E-05 | -1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.15 | mm | 0.064 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.203 mm follows from the table.
