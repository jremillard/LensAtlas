# Camera lens, 5 elements

- lens: US11249285B2/example-9
- source: US11249285B2
- example: Example 9, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 5.771 mm.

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
| 1 | 7.102 | 1.2 | 1.51633 / 64.1 | element 1 |
| 2 | 4.408 | 7.57 | air |  |
| 3 | -5.148 | 3.5 | 1.51633 / 64.1 | element 2 |
| 4 | -6.461 | 0.1 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.552 | 2.47 | 1.6779 / 55.3 | element 3, asphere |
| 7 | -11.812 | 0.24 | air | asphere |
| 8 | 12.224 | 0.86 | 1.95906 / 17.5 | element 4 |
| 9 | 5.292 | 1.06 | air |  |
| 10 | 7 | 3.5 | 1.497 / 81.5 | element 5, asphere |
| 11 | 7.993 | 2.68 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.08E-04 | -4.72E-06 | -1.05E-06 | 0 |
| 7 | 0 | 2.02E-03 | -1.06E-04 | 2.77E-06 | 0 |
| 10 | 0.91818 | 1.85E-03 | -2.8E-04 | 8.43E-06 | -1.15E-06 |
| 11 | 3.2362 | 3.21E-03 | -4.49E-05 | 9.68E-07 | -9.45E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.12 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.771 mm follows from the table.
