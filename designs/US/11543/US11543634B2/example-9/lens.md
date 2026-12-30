# Miniature camera lens, 7 elements, 6.24 mm, f/1.86

- lens: US11543634B2/example-9
- source: US11543634B2
- example: Example 9, in text.md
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
| 1 | infinity | -0.8581 | air | 0 in the patent, stop |
| 2 | 1.8971 | 1.2407 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -11.098 | 0.03 | air | 2 in the patent, asphere |
| 4 | 54.6785 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.457 | 0.0428 | air | 4 in the patent, asphere |
| 6 | 1.9958 | 0.2705 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.4931 | 0.3459 | air | 6 in the patent, asphere |
| 8 | 8.6424 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 3.4846 | 0.5346 | air | 8 in the patent, asphere |
| 10 | 41.7658 | 0.3656 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -16.4405 | 0.6852 | air | 10 in the patent, asphere |
| 12 | 4.3764 | 0.2521 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 3.8994 | 0.476 | air | 12 in the patent, asphere |
| 14 | -5.7144 | 0.4759 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 20.2132 | 0.3923 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2984 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.001 | -2.378E-03 | -3.0626E-03 | 6.0259E-03 | -9.9209E-03 | 9.5054E-03 | -5.7222E-03 | 2.0818E-03 |
| 3 | -2.1746 | -2.3665E-02 | 4.6679E-02 | -5.2179E-02 | 5.1971E-02 | -4.0171E-02 | 2.1191E-02 | -7.0573E-03 |
| 4 | 99 | -4.1236E-02 | 6.0842E-02 | -8.7589E-02 | 1.1077E-01 | -9.5365E-02 | 5.2914E-02 | -1.83E-02 |
| 5 | 0.0281 | -1.686E-01 | 2.1047E-01 | -4.5099E-01 | 6.663E-01 | -5.7326E-01 | 2.8051E-01 | -7.0329E-02 |
| 6 | -0.0366 | -1.7877E-01 | 1.7472E-01 | -3.2405E-01 | 3.6709E-01 | -6.4141E-02 | -2.6367E-01 | 2.6877E-01 |
| 7 | -0.7799 | -9.181E-03 | 3.6278E-02 | -7.2958E-02 | 3.527E-01 | -7.5869E-01 | 1.0875E+00 | -9.9527E-01 |
| 8 | -3.1087 | -2.3698E-02 | 6.1922E-02 | 6.5386E-02 | -2.1477E-01 | 4.0851E-01 | -4.6729E-01 | 3.0678E-01 |
| 9 | -0.626 | -4.7139E-02 | 9.7875E-02 | -1.2533E-01 | 3.3497E-01 | -6.6933E-01 | 8.5649E-01 | -6.6608E-01 |
| 10 | -52.1795 | -1.0126E-01 | -6.1613E-02 | 3.6751E-01 | -1.3489E+00 | 2.8807E+00 | -3.8153E+00 | 3.0663E+00 |
| 11 | 52.2667 | -1.0093E-01 | 2.712E-02 | -1.9397E-02 | -7.468E-02 | 2.3012E-01 | -3.0869E-01 | 2.2562E-01 |
| 12 | -92.1294 | -1.0676E-01 | -9.0105E-03 | -2.9462E-02 | 4.1701E-02 | -4.501E-02 | 4.032E-02 | -2.0429E-02 |
| 13 | -92.539 | -1.0466E-01 | 7.1102E-03 | 3.511E-03 | -2.4605E-02 | 2.6694E-02 | -1.1268E-02 | 2.1674E-03 |
| 14 | 2.5925 | -2.6433E-01 | 3.3476E-01 | -2.7596E-01 | 1.5804E-01 | -6.2338E-02 | 1.6644E-02 | -2.8666E-03 |
| 15 | 45.6807 | -2.5439E-01 | 2.5734E-01 | -1.9939E-01 | 1.1334E-01 | -4.5817E-02 | 1.2518E-02 | -2.1764E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.2233E-04 | 3.6315E-05 |
| 3 | 1.3351E-03 | -1.0909E-04 |
| 4 | 3.6203E-03 | -3.1586E-04 |
| 5 | 5.6586E-03 | 4.7149E-04 |
| 6 | -1.0669E-01 | 1.5753E-02 |
| 7 | 5.0938E-01 | -1.0861E-01 |
| 8 | -1.0297E-01 | 1.3328E-02 |
| 9 | 2.8495E-01 | -4.9471E-02 |
| 10 | -1.3792E+00 | 2.6678E-01 |
| 11 | -8.8416E-02 | 1.4714E-02 |
| 12 | 5.1323E-03 | -5.02E-04 |
| 13 | -1.6841E-04 | 1.8728E-06 |
| 14 | 2.8659E-04 | -1.2599E-05 |
| 15 | 2.1648E-04 | -9.3287E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.142 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.8 %
  short (6.126 instead of 6.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.226 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.126 mm and the patent prints 6.24. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
