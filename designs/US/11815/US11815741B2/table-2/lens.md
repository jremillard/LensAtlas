# Camera lens, 8 elements, not given mm, f/1.65

- lens: US11815741B2/table-2
- source: US11815741B2
- example: Table 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens system".
It has 8 elements with spherical surfaces only. The patent prints no focal length; the table gives
6.347 mm at f/1.65.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter 3.847.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12 | 0.85 | 1.772 / 49 | element 1 |
| 2 | 6 | 2.2657 | air |  |
| 3 | -3 | 0.8521 | 1.534 / 56 | element 2 |
| 4 | -5.9505 | 0.4668 | air |  |
| 5 | 39.99 | 0.7925 | 1.64 / 23 | element 3 |
| 6 | 33.6101 | 0.2 | air |  |
| 7 | 10.0026 | 2.7 | 1.772 / 49 | element 4 |
| 8 | -14.1963 | 0.7 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | 6.8415 | 3.2591 | 1.534 / 56 | element 5 |
| 11 | -6.8622 | 0.2 | air |  |
| 12 | -5.2588 | 0.5 | 1.64 / 23 | element 6 |
| 13 | 16.7391 | 0.807 | air |  |
| 14 | 9.9922 | 2.8 | 1.535 / 56 | element 7 |
| 15 | -5.2009 | 0.5023 | air |  |
| 16 | 8.972 | 1.3045 | 1.534 / 56 | element 8 |
| 17 | 3.2715 | 0.8 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64 |  |
| 19 | infinity | 1.3 | air |  |
| 20 | infinity | 0.4 | 1.517 / 64 |  |
| 21 | infinity | 0.098 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.098 | mm | 0.13 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this
  example. The lens was taken because real rays focus sharply at the image plane that the printed
  distances give.
- Focal length: 6.347 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.65.
- An aspheric term of the stop, read by the program from a column that is not one, was removed.
- The text of the patent has no table of aspheric terms, and with spherical surfaces real rays leave
  a blur of 0.02 to 0.3 mm. The surfaces are probably aspheric, and their terms are missing here.
