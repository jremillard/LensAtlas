# Camera lens, 5 elements

- lens: US11249285B2/example-12
- source: US11249285B2
- example: Example 12, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 5.507 mm.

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
| 1 | 7.846 | 1.2 | 1.51633 / 64.1 | element 1 |
| 2 | 3.225 | 2.51 | air |  |
| 3 | -4.398 | 4.18 | 1.804 / 46.6 | element 2 |
| 4 | -6.305 | 0.1 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 13.375 | 1.97 | 1.603 / 65.5 | element 3, asphere |
| 7 | -42.256 | 0.14 | air | asphere |
| 8 | 11.047 | 2.93 | 1.95906 / 17.5 | element 4 |
| 9 | 5.408 | 0.1 | air |  |
| 10 | 5.049 | 3.24 | 1.48749 / 70.2 | element 5, asphere |
| 11 | -6.798 | 7.02 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.207E-03 | -6.146E-05 | -7.671E-06 | 0 |
| 7 | 0 | -1.385E-03 | -1.073E-04 | -1.202E-06 | 0 |
| 10 | -1.73639 | 9.737E-04 | -7.436E-05 | 2.054E-07 | 1.624E-07 |
| 11 | 1 | 1.533E-03 | 3.287E-06 | -3.701E-07 | -7.522E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.507 mm follows from the table.
