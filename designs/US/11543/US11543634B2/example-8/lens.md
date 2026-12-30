# Miniature camera lens, 7 elements, 6.2 mm, f/1.86

- lens: US11543634B2/example-8
- source: US11543634B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 1.86
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.2 mm at f/1.86, with a
half field of 23.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7495 | air | 0 in the patent, stop |
| 2 | 1.8974 | 1.2364 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -11.6943 | 0.0304 | air | 2 in the patent, asphere |
| 4 | 39.6279 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4464 | 0.0348 | air | 4 in the patent, asphere |
| 6 | 1.9823 | 0.272 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.4417 | 0.2993 | air | 6 in the patent, asphere |
| 8 | 7.0497 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 3.4685 | 0.5669 | air | 8 in the patent, asphere |
| 10 | -11.7373 | 0.4011 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -6.614 | 0.6758 | air | 10 in the patent, asphere |
| 12 | 4.1147 | 0.2707 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 3.9404 | 0.4404 | air | 12 in the patent, asphere |
| 14 | -5.808 | 0.5629 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 19.5854 | 0.3924 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2985 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0008 | -2.6159E-03 | -6.953E-04 | -2.3187E-04 | -2.2915E-04 | 3.3723E-04 | -3.4999E-04 | 1.8051E-04 |
| 3 | -1.9088 | -2.389E-02 | 4.9042E-02 | -5.8276E-02 | 5.9851E-02 | -4.616E-02 | 2.3832E-02 | -7.6565E-03 |
| 4 | 99 | -4.0477E-02 | 6.1866E-02 | -9.8784E-02 | 1.3493E-01 | -1.2161E-01 | 6.9097E-02 | -2.3885E-02 |
| 5 | 0.0315 | -1.706E-01 | 2.3569E-01 | -5.8818E-01 | 1.0214E+00 | -1.0769E+00 | 6.965E-01 | -2.7018E-01 |
| 6 | -0.0347 | -1.805E-01 | 2.1052E-01 | -5.1232E-01 | 8.62E-01 | -7.8545E-01 | 3.4167E-01 | -2.1964E-02 |
| 7 | -0.7328 | -7.8123E-03 | 3.226E-02 | -9.3854E-02 | 4.744E-01 | -1.0184E+00 | 1.4165E+00 | -1.2751E+00 |
| 8 | -3.1902 | -2.4183E-02 | 7.1601E-02 | -5.5569E-02 | 2.2797E-01 | -4.4252E-01 | 5.345E-01 | -4.2905E-01 |
| 9 | -0.3256 | -3.8777E-02 | 8.8985E-02 | -1.703E-01 | 5.5751E-01 | -1.1674E+00 | 1.5221E+00 | -1.2111E+00 |
| 10 | 82.2948 | -9.5236E-02 | -3.7567E-02 | 2.6361E-01 | -1.1259E+00 | 2.6801E+00 | -3.8931E+00 | 3.3957E+00 |
| 11 | 5.7881 | -9.6113E-02 | 2.2482E-02 | 1.1893E-02 | -1.4847E-01 | 3.3791E-01 | -4.0825E-01 | 2.8255E-01 |
| 12 | -80.3673 | -8.7043E-02 | -4.9224E-02 | 5.7435E-02 | -4.6752E-02 | 1.5624E-02 | 7.3871E-03 | -7.6879E-03 |
| 13 | -78.8917 | -1.1998E-01 | 1.6528E-02 | -4.8506E-03 | -4.2562E-04 | -1.3417E-03 | 3.8527E-03 | -2.1159E-03 |
| 14 | 3.1371 | -2.132E-01 | 2.1494E-01 | -1.4829E-01 | 7.6459E-02 | -2.8858E-02 | 7.7676E-03 | -1.3991E-03 |
| 15 | 46.4556 | -1.84E-01 | 1.5162E-01 | -9.6908E-02 | 4.7242E-02 | -1.7196E-02 | 4.3452E-03 | -7.0522E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.1493E-05 | 5.8348E-06 |
| 3 | 1.3806E-03 | -1.0658E-04 |
| 4 | 4.5815E-03 | -3.7436E-04 |
| 5 | 5.7434E-02 | -5.1171E-03 |
| 6 | -3.2563E-02 | 8.0134E-03 |
| 7 | 6.5481E-01 | -1.4142E-01 |
| 8 | 2.0695E-01 | -4.3306E-02 |
| 9 | 5.3309E-01 | -9.7024E-02 |
| 10 | -1.6441E+00 | 3.3938E-01 |
| 11 | -1.067E-01 | 1.7209E-02 |
| 12 | 2.2708E-03 | -2.3187E-04 |
| 13 | 4.5743E-04 | -3.5616E-05 |
| 14 | 1.4927E-04 | -7.0615E-06 |
| 15 | 6.5598E-05 | -2.6393E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.137 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.8 %
  short (6.091 instead of 6.2 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.187 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.091 mm and the patent prints 6.2. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
