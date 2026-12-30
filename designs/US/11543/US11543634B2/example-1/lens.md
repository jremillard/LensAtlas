# Miniature camera lens, 7 elements, 6.24 mm, f/1.86

- lens: US11543634B2/example-1
- source: US11543634B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 1.86
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.24 mm at f/1.86, with a
half field of 23.8 degrees.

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
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8716 | air | 0 in the patent, stop |
| 2 | 1.8907 | 1.2462 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -10.8545 | 0.03 | air | 2 in the patent, asphere |
| 4 | 44.8167 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.3644 | 0.0381 | air | 4 in the patent, asphere |
| 6 | 1.9028 | 0.2815 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.4481 | 0.268 | air | 6 in the patent, asphere |
| 8 | 4.2585 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 2.4948 | 0.6332 | air | 8 in the patent, asphere |
| 10 | -12.8565 | 0.3796 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -7.0347 | 0.6239 | air | 10 in the patent, asphere |
| 12 | 8.3459 | 0.2412 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 8.3154 | 0.4068 | air | 12 in the patent, asphere |
| 14 | -6.5034 | 0.5182 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 8.4931 | 0.3936 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2997 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0033 | -2.343E-03 | -3.4694E-03 | 5.8049E-03 | -8.1934E-03 | 6.774E-03 | -3.5659E-03 | 1.1431E-03 |
| 3 | -2.2739 | -2.1309E-02 | 3.3038E-02 | -2.0251E-02 | 1.0697E-02 | -7.695E-03 | 5.1936E-03 | -2.21E-03 |
| 4 | 53.867 | -3.3838E-02 | 2.6692E-02 | -1.1989E-02 | 1.3283E-02 | -1.8372E-02 | 1.5282E-02 | -7.1979E-03 |
| 5 | 0.0254 | -1.509E-01 | 7.4689E-02 | -4.833E-02 | 6.2449E-02 | -8.5018E-02 | 8.135E-02 | -4.6697E-02 |
| 6 | -0.0184 | -1.6091E-01 | 4.1931E-02 | 3.0052E-02 | 7.042E-03 | -1.0562E-01 | 1.3367E-01 | -7.5323E-02 |
| 7 | -0.4496 | -4.0676E-03 | 1.4239E-02 | -9.0999E-02 | 7.2766E-01 | -1.7488E+00 | 2.3257E+00 | -1.8416E+00 |
| 8 | 0.3413 | -1.9321E-02 | 4.9317E-03 | 2.7873E-01 | -6.9008E-01 | 1.2079E+00 | -1.4377E+00 | 1.0657E+00 |
| 9 | 0.1263 | -4.4478E-02 | 1.0654E-01 | -2.9272E-01 | 1.1098E+00 | -2.5149E+00 | 3.488E+00 | -2.9222E+00 |
| 10 | 77.0426 | -8.4495E-02 | -7.8299E-02 | 2.4916E-01 | -6.4174E-01 | 1.0322E+00 | -1.0598E+00 | 6.7231E-01 |
| 11 | 9.8551 | -8.4834E-02 | 1.3136E-02 | -7.9321E-02 | 1.8367E-01 | -2.4405E-01 | 1.9724E-01 | -9.5468E-02 |
| 12 | -99 | -1.0298E-01 | -1.2021E-02 | 8.7077E-02 | -2.7624E-01 | 3.318E-01 | -2.0029E-01 | 6.5994E-02 |
| 13 | -50.0326 | -1.6274E-01 | 1.8892E-01 | -2.1715E-01 | 1.0498E-01 | -4.1491E-03 | -1.5221E-02 | 6.1296E-03 |
| 14 | 2.8659 | -2.9039E-01 | 4.2708E-01 | -3.7294E-01 | 2.0809E-01 | -7.5649E-02 | 1.804E-02 | -2.7516E-03 |
| 15 | 4.762 | -2.9371E-01 | 3.2295E-01 | -2.6711E-01 | 1.5541E-01 | -6.2223E-02 | 1.6529E-02 | -2.7625E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.0831E-04 | 1.6444E-05 |
| 3 | 5.0627E-04 | -4.7962E-05 |
| 4 | 1.8019E-03 | -1.8846E-04 |
| 5 | 1.4349E-02 | -1.8359E-03 |
| 6 | 2.0643E-02 | -2.2988E-03 |
| 7 | 8.2145E-01 | -1.5817E-01 |
| 8 | -4.3428E-01 | 7.3949E-02 |
| 9 | 1.3633E+00 | -2.6981E-01 |
| 10 | -2.5198E-01 | 4.5064E-02 |
| 11 | 2.4079E-02 | -2.0513E-03 |
| 12 | -1.1336E-02 | 7.9442E-04 |
| 13 | -1.0031E-03 | 6.2289E-05 |
| 14 | 2.4593E-04 | -9.8668E-06 |
| 15 | 2.6203E-04 | -1.0719E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.149 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.9 %
  short (6.121 instead of 6.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.226 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.121 mm and the patent prints 6.24. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
