# Camera lens, 5 elements

- lens: US11249285B2/example-1
- source: US11249285B2
- example: Example 1, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 5.414 mm.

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
| 1 | 9.166 | 1.2 | 1.713 / 53.9 | element 1 |
| 2 | 4.109 | 5.53 | air |  |
| 3 | -4.819 | 2.67 | 1.816 / 46.6 | element 2 |
| 4 | -6.196 | 0.78 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 7.084 | 2.52 | 1.618 / 63.3 | element 3, asphere |
| 7 | -12.006 | 1.49 | air | asphere |
| 8 | 9.642 | 1.2 | 1.95906 / 17.5 | element 4 |
| 9 | 4.611 | 0.3 | air |  |
| 10 | 6.873 | 2.39 | 1.51633 / 64.1 | element 5, asphere |
| 11 | -26.522 | 5.3 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.04523 | -3.47616E-04 | -2.28025E-06 | -3.31707E-07 | -6.09738E-08 |
| 7 | -0.5085 | 9.69496E-04 | -3.50464E-05 | -3.07315E-07 | -2.38562E-08 |
| 10 | 1.98738 | 2.23519E-03 | -8.94522E-05 | -8.8395E-07 | -3.5138E-07 |
| 11 | -101.648 | 1.82948E-03 | 3.19649E-05 | 3.65492E-06 | -5.45364E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.414 mm follows from the table.
