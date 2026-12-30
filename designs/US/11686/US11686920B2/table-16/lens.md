# Miniature camera lens, 6 elements

- lens: US11686920B2/table-16
- source: US11686920B2
- example: Table 16, in text.md
- type: miniature camera lens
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

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens
system". It has 6 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 3.202 mm.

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
| 1 | -89.277 | 0.553 | 1.5348 / 55.72 | element 1, asphere |
| 2 | 1.889 | 1.586 | air | asphere |
| 3 | 7.517 | 0.6 | 1.6612 / 20.35 | element 2, asphere |
| 4 | 17.903 | 0.43 | air | asphere |
| 5 | infinity | 0.129 | air | stop |
| 6 | -50.109 | 2.013 | 1.755 / 52.3 | element 3 |
| 7 | -3.995 | 0.336 | air |  |
| 8 | 10.285 | 1.382 | 1.5348 / 55.72 | element 4, asphere |
| 9 | -17.065 | 0.105 | air | asphere |
| 10 | -12.604 | 0.496 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 4.469 | 0.2 | air | asphere |
| 12 | 2.968 | 1.519 | 1.5348 / 55.72 | element 6, asphere |
| 13 | -9.847 | 0.5 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 3.2 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 17 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.1E-05 | -3.2E-05 | 0 |
| 2 | -0.070237 | -1.152E-03 | -1.5E-04 | 0 |
| 3 | -1.91777 | 1.147E-03 | -3.01E-04 | 6.75E-04 |
| 4 | 0.92986 | 4.549E-03 | -2.6E-04 | 6.53E-04 |
| 8 | -54.81723 | 2.066E-03 | 2.17E-04 | -2E-05 |
| 9 | 22.549235 | -2.7599E-02 | 2.957E-03 | -1.19E-04 |
| 10 | 6.951181 | -1.325E-02 | 5.95E-04 | 0 |
| 11 | -25.81716 | -1.702E-03 | 1.055E-03 | -4.5E-05 |
| 12 | -8.669333 | -7.171E-03 | 1.496E-03 | -6.6E-05 |
| 13 | -52.60729 | -3.063E-03 | 1.16E-04 | 2E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.064 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.202 mm follows from the table.
