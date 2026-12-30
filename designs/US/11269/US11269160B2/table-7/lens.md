# Camera lens, 7 elements

- lens: US11269160B2/table-7
- source: US11269160B2
- example: Table 7, in text.md
- type: camera lens
- elements: 7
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

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +--- +-+ or +--++-+ refractive powers". It has 7 elements and 4 aspheric
surfaces. The patent prints no focal length; the table gives 23.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.452 | 6.869 | 1.773 / 49.6 | element 1 |
| 2 | 72.243 | 0.1 | air |  |
| 3 | 20 | 3.123 | 1.517 / 52.2 | element 2 |
| 4 | 9.181 | 1.977 | air |  |
| 5 | 13.973 | 3.508 | 1.822 / 24 | element 3, asphere |
| 6 | 7.921 | 2.934 | air | asphere |
| 7 | infinity | 3.647 | air | stop |
| 8 | -11.656 | 3.94 | 1.803 / 45.5 | element 4 |
| 9 | -13.614 | 0.1 | air |  |
| 10 | 31.021 | 5.152 | 1.804 / 46.6 | element 5 |
| 11 | -14.842 | 0 | air |  |
| 12 | -14.842 | 1.2 | 1.741 / 27.8 | element 6 |
| 13 | 25.364 | 2.476 | air |  |
| 14 | 26.145 | 7.673 | 1.694 / 53.2 | element 7, asphere |
| 15 | -16.889 | 3 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 3 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.2 |  |
| 19 | infinity | 10.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.45E-04 | -9.21E-07 | 3.86E-09 |
| 6 | 0 | -2.66E-04 | -2.74E-06 | -1.57E-10 |
| 14 | 0 | -3.42E-05 | 5.8E-08 | -1.51E-10 |
| 15 | 0 | 2.56E-05 | 3.35E-08 | 1.96E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 10.403 | mm | 0.47 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 23.44 mm follows from the table.
