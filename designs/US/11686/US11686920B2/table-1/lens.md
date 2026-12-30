# Camera lens, 6 elements, 3.2 mm

- lens: US11686920B2/table-1
- source: US11686920B2
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens system".
It has 6 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 3.203
mm.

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
| 3 | -0.984959 | -0.004207 | 0.000373 | -0.000353 |  |
| 4 | 18.400288 | 0.002266 | -0.00016 |  |  |
| 6 | 5.680808 | 0.015847 | 0.001601 | -0.000682 | 0.000239 |
| 7 | 0.140001 | 0.006007 | -0.000822 | -2e-06 |  |
| 10 | 0.075623 | 0.001234 | -0.001957 | 0.000277 | -1.3e-05 |
| 11 | -0.961879 | -0.023497 | 0.006347 | -0.000885 | 4.8e-05 |
| 12 | -1.913323 | -0.024659 | 0.007334 | -0.000952 | 4.4e-05 |
| 13 | -11.54384 | -0.002763 | 5.4e-05 | 8.4e-05 | -1e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.013 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.15 | mm | 0.064 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
