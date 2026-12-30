# Miniature camera lens, 3 elements

- lens: US8345359B1/example-3
- source: US8345359B1
- example: Third specification, tables 5 and 6, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Hon Hai from the patent "Lens system". It has 3 elements, all with
aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.795 | 0.578 | 1.58 / 59 | element 1, asphere |
| 2 | 3.51 | 0.243 | air | asphere |
| 3 | infinity | 0.153 | air | stop |
| 4 | -3.801 | 1.236 | 1.56 / 50 | element 2, asphere |
| 5 | -0.6 | 0.081 | air | asphere |
| 6 | 2.389 | 0.427 | 1.6 / 25 | element 3, asphere |
| 7 | 0.643 | 0.609 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.167 | cover glass |
| 9 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.4138 | 8.342E-02 | 6.263E-02 | -3.1799E-01 | 1.02811E+00 | -1.31985E+00 | 7.0862E-01 | 0 |
| 2 | 10.7754 | 3.3252E-01 | -7.3958E-01 | 2.43129E+00 | -4.51461E+00 | 5.63367E+00 | -5.04587E+00 | 0 |
| 4 | 14.1972 | -2.3491E-01 | -2.34907E+00 | 1.664228E+01 | -2.804916E+01 | -1.352066E+01 | -9.1731E-01 | 0 |
| 5 | -0.8615 | 2.899E-01 | -8.7926E-01 | 1.45126E+00 | -1.39766E+00 | 1.1436E-01 | 6.0182E-01 | 0 |
| 6 | -13.9079 | -6.1484E-01 | 3.7471E-01 | -5.753E-02 | -2.883E-02 | 5.163E-02 | -3.074E-02 | 4.75E-03 |
| 7 | -4.4099 | -3.288E-01 | 2.4323E-01 | -1.217E-01 | 3.321E-02 | -5.16E-03 | 1.36E-03 | -3.3E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.05 | mm | 0.02 | printed | table 5 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length, F-number or field. The table gives a focal length of 1.889 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
