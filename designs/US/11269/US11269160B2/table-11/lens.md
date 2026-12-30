# Camera lens, 7 elements

- lens: US11269160B2/table-11
- source: US11269160B2
- example: Table 11, in text.md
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
surfaces. The patent prints no focal length; the table gives 26.64 mm.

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
| 1 | 36.734 | 8 | 1.773 / 49.62 | element 1 |
| 2 | 189.071 | 0.2 | air |  |
| 3 | 18.422 | 8 | 1.785 / 25.72 | element 2 |
| 4 | 10.55 | 2.981 | air |  |
| 5 | 23.783 | 3.345 | 1.81 / 40.95 | element 3, asphere |
| 6 | 9.58 | 8.505 | air | asphere |
| 7 | infinity | 3.62 | air | stop |
| 8 | -57.018 | 5.561 | 1.729 / 54.67 | element 4 |
| 9 | -24.7 | 0.2 | air |  |
| 10 | 31.009 | 4.235 | 1.729 / 54.67 | element 5 |
| 11 | -31.148 | 0.2 | air |  |
| 12 | -35.897 | 1.2 | 1.785 / 25.72 | element 6 |
| 13 | 25.276 | 6.638 | air |  |
| 14 | 31.303 | 8 | 1.67 / 55.43 | element 7, asphere |
| 15 | -22.378 | 1 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.17 |  |
| 17 | infinity | 19.556 | air |  |
| 18 | infinity | 0.5 | 1.498 / 66.95 |  |
| 19 | infinity | 1.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.58E-04 | 4.68E-07 | -7.44E-10 | 0 |
| 6 | 0 | -2.63E-04 | 3.57E-07 | -1.16E-08 | 0 |
| 14 | 0 | -8.26E-06 | -5.61E-09 | 5.07E-11 | 0 |
| 15 | 0 | 2.18E-05 | -3.94E-09 | 6.69E-11 | 1.01E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.208 | mm | 0.53 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 26.64 mm follows from the table.
