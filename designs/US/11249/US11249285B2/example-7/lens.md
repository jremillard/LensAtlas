# Camera lens, 5 elements

- lens: US11249285B2/example-7
- source: US11249285B2
- example: Example 7, in text.md
- type: camera lens
- elements: 5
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

A camera lens by KYOCERA Corporation from the patent "Imaging lens with five lenses of --+-+
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 5.503 mm.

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
| 1 | 7.813 | 1.2 | 1.51633 / 64.1 | element 1 |
| 2 | 3.299 | 2.66 | air |  |
| 3 | -4.561 | 4.18 | 1.804 / 46.6 | element 2 |
| 4 | -6.58 | 0.2 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 14.328 | 2.2 | 1.603 / 65.5 | element 3, asphere |
| 7 | -23.391 | 0.5 | air | asphere |
| 8 | 10.22 | 2.46 | 1.95906 / 17.5 | element 4 |
| 9 | 5.239 | 0.1 | air |  |
| 10 | 5.054 | 3.04 | 1.48749 / 70.2 | element 5, asphere |
| 11 | -7.832 | 6.85 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.24453E-03 | -5.33709E-05 | -7.01251E-06 | 0 |
| 7 | 0 | -1.37552E-03 | -8.95013E-05 | -1.04995E-06 | 0 |
| 10 | -1.53582 | 1.13863E-03 | -6.70883E-05 | 7.97516E-07 | 1.40271E-07 |
| 11 | 1 | 1.48221E-03 | -1.95814E-06 | -2.08877E-06 | 1.8425E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.503 mm follows from the table.
