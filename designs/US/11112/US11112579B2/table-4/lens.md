# Camera lens, 4 elements, 12.56 mm

- lens: US11112579B2/table-4
- source: US11112579B2
- example: Table 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.56
- f_number: not given
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical lens assembly". It has 4
elements and 8 aspheric surfaces. The focal length is 12.56 mm, with a half field of 14.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 14.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6388 | air | 0 in the patent, stop |
| 2 | 4.0135 | 2.084 | 1.546 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | -24.6534 | 0.022 | air | 2 in the patent, asphere |
| 4 | -11.1616 | 2.4443 | 1.656 / 21.52 | 3 in the patent, element 2, asphere |
| 5 | 50.073 | 0.0923 | air | 4 in the patent, asphere |
| 6 | 10.064 | 1.01 | 1.546 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | 9.7181 | 1.2424 | air | 6 in the patent, asphere |
| 8 | 18.969 | 1.1212 | 1.546 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | 5.6211 | 0.6502 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 3.6537 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.4966 | -9.8297E-04 | -1.5476E-04 | -1.6844E-05 | -4.447E-06 | 0 | 0 |
| 3 | -58.7395 | -1.9021E-04 | -1.7851E-03 | 3.2613E-04 | -2.1797E-05 | 0 | 0 |
| 4 | -27.6298 | 4.7316E-03 | -1.4448E-03 | 3.0921E-04 | -1.8214E-05 | 0 | 0 |
| 5 | -82.79 | -5.0491E-03 | 8.6249E-03 | -1.8486E-03 | 1.2447E-04 | 0 | 0 |
| 6 | -8.2283 | -3.1566E-02 | 1.5451E-02 | -3.1849E-03 | 2.2242E-04 | 0 | 0 |
| 7 | 4.9839 | -3.7551E-02 | 9.4161E-03 | -1.814E-03 | 1.4342E-04 | 0 | 0 |
| 8 | 6.366 | -5.2749E-02 | 2.7826E-03 | -2.9475E-04 | 4.4266E-04 | -2.4152E-04 | 3.6796E-05 |
| 9 | 6.0631 | -4.0456E-02 | 2.2461E-03 | 1.3818E-03 | -8.4079E-04 | 1.8626E-04 | -1.8002E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.56 | mm | 0.0502 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two rows for S1 (-9.6000E-04, ... and -9.8297E-04, ...). The second one is used:
  the rays meet better with it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
