# Camera lens, 7 elements

- lens: US10185126B2/example-1
- source: US10185126B2
- example: Example 1, in text.md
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

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 2 aspheric surfaces. The patent prints no focal length; the table gives 1.868 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11 | 0.7 | 1.772 / 49.6 | element 1 |
| 2 | 3 | 1.91 | air |  |
| 3 | 14.96 | 0.5 | 1.516 / 64.2 | element 2 |
| 4 | 2.992 | 1.403 | air |  |
| 5 | -3.5 | 2.201 | 1.804 / 46.5 | element 3 |
| 6 | -4.74 | 0.1 | air |  |
| 7 | 5.5 | 2 | 1.749 / 35 | element 4 |
| 8 | 60 | 0.543 | air |  |
| 9 | infinity | 1.352 | air | stop |
| 10 | 5.107 | 2.5 | 1.612 / 58.6 | element 5 |
| 11 | -3 | 0 | air |  |
| 12 | -3 | 1.3 | 1.805 / 25.4 | element 6 |
| 13 | 13.222 | 0.187 | air |  |
| 14 | 4.358 | 2.449 | 1.618 / 63.8 | element 7, asphere |
| 15 | -5.745 | 1 | air | asphere |
| 16 | infinity | 0.8 | 1.516 / 64.2 |  |
| 17 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -2.129839 | -3.4231E-03 | 3.008E-04 | -1.79E-05 |
| 15 | -1.2602675 | 7.732E-04 | 4.72E-05 | 1.7E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.03 | mm | 0.037 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.868 mm follows from the table.
