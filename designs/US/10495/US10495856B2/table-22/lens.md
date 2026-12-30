# Camera lens, 8 elements, 6.031 mm

- lens: US10495856B2/table-22
- source: US10495856B2
- example: Table 22, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.031
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Wide-angle lenses with low distortion". It has 8 elements with
6 aspheric surfaces. The focal length is 6.031 mm.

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
| 1 | 19.347 | 2.06 | 1.689 / 52.782 | element 1, asphere |
| 2 | 6.533 | 6.735 | air | asphere |
| 3 | infinity | 1.545 | 1.593 / 68.695 | element 2 |
| 4 | 10.056 | 5.272 | air |  |
| 5 | 44.988 | 5.394 | 1.697 / 55.534 | element 3 |
| 6 | -44.988 | 0.206 | air |  |
| 7 | 12.488 | 3.644 | 1.713 / 53.868 | element 4 |
| 8 | infinity | 6.125 | air |  |
| 9 | infinity | 0.101 | air | stop |
| 10 | 31.556 | 4 | 1.593 / 68.695 | element 5 |
| 11 | -4.532 | 0.824 | 1.728 / 28.315 | element 6 |
| 12 | -16.829 | 4.322 | air |  |
| 13 | -8.789 | 1.718 | 1.535 / 56.197 | element 7, asphere |
| 14 | -7.183 | 0.206 | air | asphere |
| 15 | 12.824 | 2.936 | 1.535 / 56.197 | element 8, asphere |
| 16 | 16.539 | 0.523 | air | asphere |
| 17 | infinity | 0.523 | 1.517 / 64.212 |  |
| 18 | infinity | 2.06 | air |  |
| 19 | infinity | 0.824 | 1.517 / 64.167 |  |
| 20 | infinity | 0.448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.3394108E-05 | 9.7863401E-08 | -1.8734545E-10 |
| 2 | -0.709 | -3.9636432E-05 | -1.3310784E-06 | -1.0978353E-08 |
| 13 | 0 | 7.1872384E-04 | 9.0672693E-06 | 0 |
| 14 | -0.0176 | 8.8963655E-04 | 1.3829828E-05 | 2.1285903E-07 |
| 15 | 0 | -8.2144529E-04 | 5.384005E-06 | 0 |
| 16 | 0 | -1.2938119E-03 | 1.5619045E-05 | -1.2720579E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.031 | mm | 0.0241 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.448 | mm | 0.12 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The second check read the aspheric table (Table 23) and the conic constants of surfaces 2 and 14
  (-0.709 and -0.0176), which were missing; the conic constants in the file had been those of
  Example 14. The focal length is printed in Table 28. The patent prints no F-number or field for
  this example.
