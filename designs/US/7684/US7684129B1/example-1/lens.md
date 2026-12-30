# Wide-angle lens, 2 elements

- lens: US7684129B1/example-1
- source: US7684129B1
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Hon Hai Precision Industry Co., Ltd. from the patent "Imaging lens system with
high resolution and short length". It has 2 elements and 4 aspheric surfaces. The patent prints no
focal length; the table gives 1.162 mm, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.800353 | 0.414264 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 0.964198 | 0.16 | air | asphere |
| 3 | -1.85625 | 0.508718 | 1.85135 / 40.1 | element 2, asphere |
| 4 | -0.73225 | 0.170241 | air | asphere |
| 5 | infinity | 0.145 | 1.5168 / 64.167 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | infinity | 0.35 | 1.5168 / 64.167 |  |
| 8 | infinity | 0.094382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.270942 | 6.5045E-02 | 9.85983E-01 | -6.2622E-01 | 2.738321E+00 |
| 2 | 9.329752 | 1.464E-02 | -1.76215E+01 | -8.8352E+00 | -8.77896E+02 |
| 3 | 10.0096 | -7.6205E-01 | 3.337396E+00 | -3.86229E+01 | -1.69091E+02 |
| 4 | 0.510135 | 2.71836E-01 | -1.15815E+00 | 3.819456E+00 | -2.71156E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.094382 | mm | 0.023 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.162 mm follows from the table.
