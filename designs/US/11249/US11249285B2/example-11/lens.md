# Camera lens, 5 elements

- lens: US11249285B2/example-11
- source: US11249285B2
- example: Example 11, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 5.282 mm.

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
| 1 | 12.07 | 1.2 | 1.6223 / 53.2 | element 1 |
| 2 | 4.416 | 5.58 | air |  |
| 3 | -5.48 | 3 | 1.816 / 46.6 | element 2 |
| 4 | -7.246 | 1.98 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 7.684 | 3.08 | 1.618 / 63.3 | element 3, asphere |
| 7 | -11.719 | 1.54 | air | asphere |
| 8 | 8.976 | 1.2 | 1.95906 / 17.5 | element 4 |
| 9 | 4.626 | 0.27 | air |  |
| 10 | 6.837 | 2.32 | 1.53775 / 74.7 | element 5, asphere |
| 11 | -66.253 | 5.51 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.09831 | -3.2578E-04 | -1.2959E-06 | -2.5238E-07 | -2.7034E-08 |
| 7 | -0.36775 | 9.5732E-04 | -3.3435E-05 | -2.1182E-08 | -4.986E-09 |
| 10 | 2.01855 | 2.3544E-03 | -9.0375E-05 | 1.6729E-06 | -3.4429E-07 |
| 11 | -757.21817 | 2.1657E-03 | 2.6792E-05 | 1.7784E-06 | -1.9782E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.282 mm follows from the table.
