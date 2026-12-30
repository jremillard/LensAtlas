# Miniature camera lens, 6 elements, 3.22 mm

- lens: US12320958B2/table-7
- source: US12320958B2
- example: Table 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.22 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2178 | air | 0 in the patent, stop |
| 2 | 1.2847 | 0.3706 | 1.54 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.6358 | 0.1299 | air | 2 in the patent, asphere |
| 4 | -29.407 | 0.1601 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | -64.7281 | 0.0225 | air | 4 in the patent, asphere |
| 6 | 4.5925 | 0.21 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 3.2507 | 0.1418 | air | 6 in the patent, asphere |
| 8 | -90.1906 | 0.451 | 1.54 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -3.079 | 0.4441 | air | 8 in the patent, asphere |
| 10 | -18.3948 | 0.3851 | 1.6 / 28.3 | 9 in the patent, element 5, asphere |
| 11 | -3.6594 | 0.3545 | air | 10 in the patent, asphere |
| 12 | 1.296 | 0.3359 | 1.53 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 0.6765 | 0.3639 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4053 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0494 | -4.1805E-02 | 1.1383E+00 | -1.2735E+01 | 8.7318E+01 | -3.7212E+02 | 9.9814E+02 | -1.6348E+03 |
| 3 | 5.1153 | -7.8167E-02 | -3.6258E-01 | 2.3409E+00 | -8.9006E+00 | 4.2145E+00 | 1.09E+02 | -4.464E+02 |
| 4 | -16.3995 | -1.319E-01 | 5.7588E-01 | -6.7328E+00 | 4.3038E+01 | -1.5233E+02 | 3.2491E+02 | -4.4587E+02 |
| 5 | 89.9107 | -9.6597E-03 | -8.8562E-01 | 1.2257E+01 | -1.0399E+02 | 5.4584E+02 | -1.7217E+03 | 3.1635E+03 |
| 6 | -25.1023 | -1.3932E-01 | -2.0221E-01 | 3.0941E+00 | -3.6806E+01 | 2.0894E+02 | -6.5597E+02 | 1.1425E+03 |
| 7 | -48.3004 | 8.2556E-03 | -2.0361E-01 | 1.3141E+00 | -1.0311E+01 | 4.4778E+01 | -1.1533E+02 | 1.7758E+02 |
| 8 | -90 | -3.1947E-01 | 3.8472E+00 | -4.9361E+01 | 4.1206E+02 | -2.2981E+03 | 8.7948E+03 | -2.3393E+04 |
| 9 | -0.0612 | -9.2016E-02 | -2.339E+00 | 2.7389E+01 | -1.9104E+02 | 8.6724E+02 | -2.671E+03 | 5.6847E+03 |
| 10 | 72.9948 | -3.3087E-01 | 1.1081E+00 | -6.8121E+00 | 2.8931E+01 | -8.8122E+01 | 1.9562E+02 | -3.1546E+02 |
| 11 | 1.8209 | -5.0479E-01 | 1.6851E+00 | -5.3566E+00 | 1.2842E+01 | -2.2423E+01 | 2.9086E+01 | -2.8235E+01 |
| 12 | -11.8074 | -1.0327E+00 | 1.3286E+00 | -1.1207E+00 | 7.502E-01 | -4.2489E-01 | 2.017E-01 | -7.6458E-02 |
| 13 | -4.3304 | -5.151E-01 | 7.5305E-01 | -7.6511E-01 | 5.6525E-01 | -3.0753E-01 | 1.2383E-01 | -3.7013E-02 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 1.4923E+03 | -5.8083E+02 | 0 | 0 | 0 | 0 | 0 |
| 3 | 7.3939E+02 | -4.6498E+02 | 0 | 0 | 0 | 0 | 0 |
| 4 | 4.1248E+02 | -2.1593E+02 | 0 | 0 | 0 | 0 | 0 |
| 5 | -3.0976E+03 | 1.2406E+03 | 0 | 0 | 0 | 0 | 0 |
| 6 | -1.0075E+03 | 3.3994E+02 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.4959E+02 | 5.2665E+01 | 0 | 0 | 0 | 0 | 0 |
| 8 | 4.315E+04 | -5.4093E+04 | 4.394E+04 | -2.085E+04 | 4.386E+03 | 0 | 0 |
| 9 | -8.363E+03 | 8.3451E+03 | -5.388E+03 | 2.0294E+03 | -3.384E+02 | 0 | 0 |
| 10 | 3.6501E+02 | -2.9568E+02 | 1.5978E+02 | -5.1684E+01 | 6.8687E+00 | 8.6297E-01 | -2.9134E-01 |
| 11 | 2.0504E+01 | -1.1074E+01 | 4.3843E+00 | -1.2358E+00 | 2.3453E-01 | -2.6787E-02 | 1.3856E-03 |
| 12 | 2.214E-02 | -4.7532E-03 | 7.3796E-04 | -8.0223E-05 | 5.7817E-06 | -2.479E-07 | 4.7839E-09 |
| 13 | 8.2113E-03 | -1.344E-03 | 1.5992E-04 | -1.3438E-05 | 7.5527E-07 | -2.5454E-08 | 3.8854E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.09 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 3.15 mm and the patent prints 3.22. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
