# Camera lens, 7 elements

- lens: US12072554B2/table-5
- source: US12072554B2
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

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 13.95 mm.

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
| 1 | 24.328 | 2.598 | 1.773 / 49.62 | element 1 |
| 2 | 15.264 | 9.725 | air |  |
| 3 | 500 | 2.5 | 1.835 / 42.72 | element 2 |
| 4 | 20.273 | 21.609 | air |  |
| 5 | 49.06 | 4.691 | 1.804 / 46.5 | element 3 |
| 6 | -85.802 | 10.081 | air |  |
| 7 | infinity | 6.266 | air | stop |
| 8 | 20.279 | 6.546 | 1.497 / 81.56 | element 4, asphere |
| 9 | -36.788 | 4.915 | air | asphere |
| 10 | -302.321 | 2.5 | 1.808 / 22.76 | element 5 |
| 11 | 17.125 | 1.521 | air |  |
| 12 | 22.18 | 6.392 | 1.593 / 68.62 | element 6 |
| 13 | -37.145 | 11.003 | air |  |
| 14 | -53.514 | 3.05 | 1.756 / 45.59 | element 7 |
| 15 | -120 | 0.5 | air | asphere |
| 16 | infinity | 1.1 | 1.517 / 64.17 | asphere |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 1.1 | 1.517 / 64.17 |  |
| 19 | infinity | 3.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.772 | 3.51E-06 | 4.83E-08 | 0 | 0 |
| 9 | -3.47 | 2.82E-05 | -1.04E-08 | 0 | 0 |
| 15 | 0 | 1.33E-05 | -4.56E-07 | 2.63E-10 | -4.37E-12 |
| 16 | 0 | 1.04E-05 | -6.41E-07 | 1.66E-10 | 2.85E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 3.39 | mm | 0.28 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 13.95 mm follows from the table.
