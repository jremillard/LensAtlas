# Camera lens, 5 elements

- lens: US11249285B2/example-10
- source: US11249285B2
- example: Example 10, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 5.407 mm.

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
| 1 | 10.42 | 2.16 | 1.51633 / 64.1 | element 1 |
| 2 | 3.272 | 2.67 | air |  |
| 3 | -4.48 | 2.96 | 1.816 / 46.6 | element 2 |
| 4 | -6.267 | 0.2 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 7.179 | 2.2 | 1.80809 / 22.8 | element 3, asphere |
| 7 | -74.076 | 0.32 | air | asphere |
| 8 | -21.777 | 1.2 | 1.95906 / 17.5 | element 4 |
| 9 | 8.121 | 0.1 | air |  |
| 10 | 6.818 | 3.66 | 1.59522 / 67.7 | element 5, asphere |
| 11 | -5.072 | 7.92 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.9809E-04 | 4.1441E-05 | -2.1599E-07 | 1.7352E-07 |
| 7 | 0 | 8.6123E-04 | 1.2398E-04 | -1.5108E-06 | 4.8596E-07 |
| 10 | -3.47412 | -7.0013E-04 | 4.1364E-05 | -1.3516E-06 | 7.821E-09 |
| 11 | -0.37462 | 2.5236E-04 | -2.2811E-05 | 8.7553E-07 | -7.9318E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.407 mm follows from the table.
