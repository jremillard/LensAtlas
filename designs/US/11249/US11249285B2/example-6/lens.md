# Camera lens, 5 elements

- lens: US11249285B2/example-6
- source: US11249285B2
- example: Example 6, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 9.002 mm.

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
| 1 | 5.959 | 3.5 | 1.8061 / 40.9 | element 1 |
| 2 | 3.168 | 2.49 | air |  |
| 3 | -4.79 | 1.48 | 1.804 / 46.6 | element 2 |
| 4 | -6.607 | 0.1 | air |  |
| 5 | infinity | 1.26 | air | stop |
| 6 | 8.799 | 1.8 | 1.60311 / 60.6 | element 3, asphere |
| 7 | 15.688 | 0.3 | air | asphere |
| 8 | 11.925 | 1.29 | 1.95906 / 17.5 | element 4 |
| 9 | 7.154 | 0.23 | air |  |
| 10 | 7.17 | 3.41 | 1.618 / 63.3 | element 5, asphere |
| 11 | -6.34 | 9.69 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 1.48513 | 8.41675E-04 | -1.49256E-05 | -9.06009E-07 | 2.17199E-07 |
| 7 | -22.83279 | 1.60789E-03 | 3.82592E-05 | -8.14326E-06 | 7.33927E-07 |
| 10 | -2.30459 | -3.33815E-04 | 1.72409E-06 | -1.6852E-06 | -6.31141E-08 |
| 11 | -0.74771 | -1.41737E-04 | -4.05869E-05 | 2.94111E-06 | -2.53797E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.18 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 9.002 mm follows from the table.
