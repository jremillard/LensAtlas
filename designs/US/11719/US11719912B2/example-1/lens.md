# Miniature camera lens, 6 elements, 2.11 mm

- lens: US11719912B2/example-1
- source: US11719912B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.11 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05505 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.7465 | 0.7407 | 1.54 / 55.9 | element 1, asphere |
| 2 | 1.7013 | 1.2105 | air | asphere |
| 3 | 5.8382 | 1.45 | 1.65 / 23.5 | element 2, asphere |
| 4 | 7.8946 | 0.1101 | air | asphere |
| 5 | 1.7204 | 0.7486 | 1.55 / 56.1 | element 3, asphere |
| 6 | -3.2586 | 0.2234 | air | asphere |
| 7 | -8.2824 | 0.41 | 1.67 / 20.3 | element 4, asphere |
| 8 | 5.8339 | 0.0872 | air | asphere |
| 9 | -85.65 | 0.8745 | 1.55 / 56.1 | element 5, asphere |
| 10 | -1.8722 | 0.5937 | air | asphere |
| 11 | 1.7621 | 0.5028 | 1.54 / 55.9 | element 6, asphere |
| 12 | 1.041 | 0.6065 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 44.5047 | 3.5048E-02 | -1.2905E-02 | 3.1839E-03 | -5.2002E-04 | 5.2429E-05 | -2.9434E-06 | 7.0115E-08 |
| 2 | -0.4597 | 6.2777E-02 | -7.8676E-04 | -9.2155E-03 | 3.0238E-03 | 3.0308E-03 | -1.5554E-03 | 1.2463E-04 |
| 3 | 7.2852 | -2.3075E-02 | -3.9186E-03 | -1.734E-03 | 8.5768E-03 | -9.84E-03 | 4.6221E-03 | -7.7201E-04 |
| 4 | -0.0686 | -1.0782E-01 | 1.0276E-01 | 8.6634E-01 | -4.4512E+00 | 1.0378E+01 | -1.1785E+01 | 5.3677E+00 |
| 5 | -1.8303 | -1.1895E-01 | 2.6638E-01 | -3.4848E-01 | 3.9127E-01 | -3.5368E-01 | 4.6942E-01 | -2.6054E-01 |
| 6 | -3.712 | -2.1563E-01 | 3.9258E-02 | 4.0955E-01 | -1.5044E+00 | 3.1349E+00 | -3.3362E+00 | 1.5106E+00 |
| 7 | -60.8933 | -4.004E-01 | 1.5796E-01 | -2.8202E-01 | 1.5964E+00 | -2.7109E+00 | 1.9395E+00 | -4.9026E-01 |
| 8 | -21.8775 | -1.0579E-01 | -5.1426E-03 | -3.3778E-02 | 4.015E-01 | -5.3514E-01 | 2.806E-01 | -5.3906E-02 |
| 9 | -38.0669 | 7.4032E-02 | -1.2589E-01 | -2.2274E-02 | 2.2653E-01 | -2.2263E-01 | 8.9768E-02 | -1.3424E-02 |
| 10 | -2.5617 | -8.0648E-02 | 1.0508E-01 | -1.0734E-01 | 8.2725E-02 | -5.0856E-02 | 2.0022E-02 | -3.0854E-03 |
| 11 | -11.7617 | -9.5449E-02 | -1.158E-01 | 1.5747E-01 | -9.9573E-02 | 3.4409E-02 | -6.0191E-03 | 4.1645E-04 |
| 12 | -2.752 | -1.4087E-01 | 6.9392E-02 | -2.385E-02 | 5.3953E-03 | -7.814E-04 | 6.5227E-05 | -2.3868E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.04 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.081 mm and the patent prints 2.11. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
