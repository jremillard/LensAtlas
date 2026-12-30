# Miniature camera lens, 6 elements, 3.23 mm

- lens: US12320958B2/table-3
- source: US12320958B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.23 mm.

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
| 1 | infinity | -0.1725 | air | 0 in the patent, stop |
| 2 | 1.3293 | 0.337 | 1.54 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.6369 | 0.1216 | air | 2 in the patent, asphere |
| 4 | 113.7177 | 0.1717 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | -21.9799 | 0.008 | air | 4 in the patent, asphere |
| 6 | 4.6406 | 0.21 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 2.7016 | 0.1932 | air | 6 in the patent, asphere |
| 8 | -30.1468 | 0.4598 | 1.54 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -2.9576 | 0.469 | air | 8 in the patent, asphere |
| 10 | -12.4917 | 0.3713 | 1.6 / 28.3 | 9 in the patent, element 5, asphere |
| 11 | -3.4305 | 0.3769 | air | 10 in the patent, asphere |
| 12 | 1.2409 | 0.3298 | 1.53 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 0.6755 | 0.383 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4245 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0949 | -4.8199E-02 | 1.4782E+00 | -1.6408E+01 | 1.0473E+02 | -4.086E+02 | 1.012E+03 | -1.5756E+03 |
| 3 | 2.8895 | -9.6721E-02 | -6.8609E-01 | 1.0279E+01 | -1.0131E+02 | 6.2113E+02 | -2.3694E+03 | 5.5118E+03 |
| 4 | 4.9807 | -1.3688E-01 | -3.3726E-01 | 5.4696E+00 | -6.8712E+01 | 5.1926E+02 | -2.2347E+03 | 5.5365E+03 |
| 5 | -89.186 | 8.0279E-02 | -9.0795E-01 | -1.6574E+00 | 3.7494E+01 | -1.496E+02 | 2.9167E+02 | -3.1964E+02 |
| 6 | -9.5733 | -5.8123E-02 | -6.4206E-01 | -3.4263E+00 | 4.1837E+01 | -1.8109E+02 | 4.5981E+02 | -7.7872E+02 |
| 7 | -36.1116 | 3.8046E-02 | -2.9807E-01 | 1.3779E+00 | -1.0822E+01 | 4.942E+01 | -1.2652E+02 | 1.8111E+02 |
| 8 | 90 | -1.9974E-01 | 1.2691E+00 | -1.5126E+01 | 1.2543E+02 | -7.0241E+02 | 2.7042E+03 | -7.2347E+03 |
| 9 | 1.5358 | -1.6946E-01 | -9.7401E-01 | 1.3643E+01 | -1.0455E+02 | 5.0742E+02 | -1.6449E+03 | 3.6473E+03 |
| 10 | 65.3777 | -3.6014E-01 | 1.2418E+00 | -9.1161E+00 | 4.5893E+01 | -1.6548E+02 | 4.3406E+02 | -8.3392E+02 |
| 11 | 0.6997 | -4.6824E-01 | 1.6238E+00 | -5.9045E+00 | 1.5807E+01 | -3.0292E+01 | 4.2128E+01 | -4.2733E+01 |
| 12 | -10.7439 | -8.1435E-01 | 9.3376E-01 | -7.1302E-01 | 4.5008E-01 | -2.5103E-01 | 1.183E-01 | -4.3598E-02 |
| 13 | -4.097 | -4.2809E-01 | 5.6624E-01 | -5.2524E-01 | 3.5308E-01 | -1.7304E-01 | 6.1735E-02 | -1.5955E-02 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 1.4341E+03 | -5.9201E+02 | 0 | 0 | 0 | 0 | 0 |
| 3 | -7.1752E+03 | 3.9941E+03 | 0 | 0 | 0 | 0 | 0 |
| 4 | -7.4263E+03 | 4.1747E+03 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2.0994E+02 | -7.7188E+01 | 0 | 0 | 0 | 0 | 0 |
| 6 | 8.4835E+02 | -4.3635E+02 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.337E+02 | 3.8804E+01 | 0 | 0 | 0 | 0 | 0 |
| 8 | 1.3401E+04 | -1.6814E+04 | 1.3584E+04 | -6.3451E+03 | 1.2931E+03 | 0 | 0 |
| 9 | -5.5526E+03 | 5.7089E+03 | -3.7883E+03 | 1.4645E+03 | -2.5047E+02 | 0 | 0 |
| 10 | 1.1771E+03 | -1.2156E+03 | 9.0566E+02 | -4.7292E+02 | 1.6398E+02 | -3.3865E+01 | 3.1487E+00 |
| 11 | 3.1764E+01 | -1.734E+01 | 6.9113E+00 | -1.9701E+00 | 3.829E-01 | -4.5673E-02 | 2.5286E-03 |
| 12 | 1.1957E-02 | -2.3794E-03 | 3.368E-04 | -3.295E-05 | 2.1142E-06 | -7.9951E-08 | 1.3491E-09 |
| 13 | 2.9508E-03 | -3.8077E-04 | 3.2528E-05 | -1.6216E-06 | 2.7521E-08 | 1.2214E-09 | -5.1126E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.066 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.278 mm and the patent prints 3.23. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
