# Camera lens, 7 elements

- lens: US11269160B2/table-3
- source: US11269160B2
- example: Table 3, in text.md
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
surfaces. The patent prints no focal length; the table gives 24.03 mm.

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
| 1 | 24.861 | 5.933 | 1.773 / 49.6 | element 1 |
| 2 | 77.49 | 0.2 | air |  |
| 3 | 14.625 | 6.243 | 1.785 / 25.8 | element 2 |
| 4 | 7.813 | 3.028 | air |  |
| 5 | 77.518 | 1.2 | 1.81 / 40.9 | element 3, asphere |
| 6 | 16.238 | 5.044 | air | asphere |
| 7 | infinity | 1.682 | air | stop |
| 8 | -22.427 | 3.861 | 1.729 / 54.7 | element 4 |
| 9 | -20.533 | 1.011 | air |  |
| 10 | 29.664 | 4.375 | 1.804 / 46.6 | element 5 |
| 11 | -20.091 | 0.2 | air |  |
| 12 | -20.925 | 1.2 | 1.785 / 25.8 | element 6 |
| 13 | 27.008 | 3.356 | air |  |
| 14 | 27.836 | 7.515 | 1.67 / 55.4 | element 7, asphere |
| 15 | -16.968 | 3 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.1 |  |
| 17 | infinity | 3 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.1 |  |
| 19 | infinity | 13.253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.82E-05 | 6.19E-07 | -9.18E-10 | 0 |
| 6 | 0 | -3.57E-05 | 7.26E-07 | 1.38E-08 | 0 |
| 14 | 0 | -1.99E-05 | 2.4E-08 | 1.55E-10 | 0 |
| 15 | 0 | 3.84E-05 | 3.95E-08 | 2.45E-10 | 1.41E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 13.253 | mm | 0.48 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 24.03 mm follows from the table.
