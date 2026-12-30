# Camera lens, 5 elements

- lens: US11249285B2/example-8
- source: US11249285B2
- example: Example 8, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length;
the table gives 5.374 mm.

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
| 1 | 11.741 | 1.2 | 1.51633 / 64.1 | element 1 |
| 2 | 6.969 | 9.98 | air |  |
| 3 | -3.873 | 2.18 | 1.804 / 46.6 | element 2 |
| 4 | -4.946 | 0.1 | air |  |
| 5 | infinity | 0.25 | air | stop |
| 6 | 5.079 | 2.62 | 1.59522 / 67.7 | element 3, asphere |
| 7 | -5.819 | 0.1 | air | asphere |
| 8 | 6.886 | 1.2 | 1.95906 / 17.5 | element 4 |
| 9 | 3.399 | 0.81 | air |  |
| 10 | -22.676 | 2.21 | 1.48749 / 70.2 | element 5, asphere |
| 11 | -23.312 | 2.82 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.725E-03 | -8.384E-05 | 2.381E-06 | -2.2737E-06 |
| 7 | 0 | 4.922E-03 | -5.075E-04 | 1.629E-05 | -1.2376E-06 |
| 10 | -286.3 | 1.221E-02 | -8.762E-04 | -3.653E-05 | 0 |
| 11 | 1 | 1.012E-02 | -3.006E-04 | -4.311E-05 | 2.3623E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.374 mm follows from the table.
