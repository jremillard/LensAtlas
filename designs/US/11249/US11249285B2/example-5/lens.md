# Camera lens, 5 elements

- lens: US11249285B2/example-5
- source: US11249285B2
- example: Example 5, in text.md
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
refractive powers". It has 5 elements and 5 aspheric surfaces. The patent prints no focal length; the table gives 4.306 mm.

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
| 1 | 10.373 | 3.5 | 1.53996 / 59.5 | element 1, asphere |
| 2 | 3.116 | 3.32 | air |  |
| 3 | -6.975 | 3 | 1.804 / 46.6 | element 2 |
| 4 | -8.529 | 2.89 | air |  |
| 5 | infinity | 0.74 | air | stop |
| 6 | 5.841 | 2.9 | 1.48749 / 70.2 | element 3, asphere |
| 7 | -5.073 | 0.27 | air | asphere |
| 8 | 7.25 | 1.2 | 1.95906 / 17.5 | element 4 |
| 9 | 4.097 | 0.24 | air |  |
| 10 | 5.803 | 3.57 | 1.497 / 81.5 | element 5, asphere |
| 11 | 15.15 | 3.01 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.7421E-04 | 1.392E-06 | 8.2409E-07 | -3.4151E-07 |
| 6 | -2.77738 | 6.7421E-04 | 1.392E-06 | 8.2409E-07 | -3.4151E-07 |
| 7 | 0 | 5.0177E-03 | -3.5934E-04 | 2.852E-05 | -1.1782E-06 |
| 10 | 1.84502 | 5.3352E-03 | -6.7097E-04 | 5.2956E-05 | -3.1954E-06 |
| 11 | 1 | 2.699E-03 | 6.0612E-05 | 1.638E-05 | -6.4238E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.086 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.306 mm follows from the table.
