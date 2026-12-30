# Camera lens, 7 elements

- lens: US11269160B2/table-5
- source: US11269160B2
- example: Table 5, in text.md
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
surfaces. The patent prints no focal length; the table gives 23.73 mm.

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
| 1 | 17.71 | 7.318 | 1.775 / 49.62 | element 1 |
| 2 | 55.137 | 0.1 | air |  |
| 3 | 20 | 1.632 | 1.519 / 52.19 | element 2 |
| 4 | 10.004 | 2.135 | air |  |
| 5 | 14.141 | 3.145 | 1.828 / 24.04 | element 3, asphere |
| 6 | 7.772 | 4.323 | air | asphere |
| 7 | infinity | 3.753 | air | stop |
| 8 | -12.737 | 4.755 | 1.807 / 45.53 | element 4 |
| 9 | -15.557 | 0.1 | air |  |
| 10 | 34.976 | 4.657 | 1.807 / 46.57 | element 5 |
| 11 | -20.093 | 0.443 | air |  |
| 12 | -20.152 | 1.2 | 1.746 / 27.77 | element 6 |
| 13 | 23.212 | 0.588 | air |  |
| 14 | 22.585 | 7.179 | 1.696 / 53.2 | element 7, asphere |
| 15 | -17.515 | 3 | air | asphere |
| 16 | infinity | 0.4 | 1.518 / 64.2 |  |
| 17 | infinity | 3 | air |  |
| 18 | infinity | 0.5 | 1.518 / 64.2 |  |
| 19 | infinity | 11.771 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.47E-04 | -4.62E-07 | 2.66E-09 |
| 6 | 0 | -2.45E-04 | -1.37E-06 | -1.11E-08 |
| 14 | 0 | -3.08E-05 | 7.85E-08 | -2E-10 |
| 15 | 0 | 2.08E-05 | 4.59E-08 | 1.9E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 11.771 | mm | 0.47 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 23.73 mm follows from the table.
