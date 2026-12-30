# Miniature camera lens, 10 elements, 7.29 mm, f/1.58

- lens: US11927728B2/example-6
- source: US11927728B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.29
- f_number: 1.58
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.29 mm at f/1.58, with a half field
of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7678 | air | 0 in the patent, stop |
| 2 | 3.2969 | 0.8632 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 6.7511 | 0.1788 | air | 2 in the patent, asphere |
| 4 | 9.4291 | 0.32 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 17.6639 | 0.05 | air | 4 in the patent, asphere |
| 6 | 13.0244 | 0.32 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 4.6777 | 0.1575 | air | 6 in the patent, asphere |
| 8 | 3.3515 | 0.8338 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 11.2251 | 0.4472 | air | 8 in the patent, asphere |
| 10 | 12.4663 | 0.32 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 8.5256 | 0.4416 | air | 10 in the patent, asphere |
| 12 | -10.8381 | 0.6011 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -5.3785 | 0.05 | air | 12 in the patent, asphere |
| 14 | 400 | 0.4445 | 1.68 / 19.2 | 13 in the patent, element 7, asphere |
| 15 | 35.9229 | 0.3255 | air | 14 in the patent, asphere |
| 16 | 102.0904 | 0.9172 | 1.67 / 20.4 | 15 in the patent, element 8, asphere |
| 17 | -18.9413 | 0.4955 | air | 16 in the patent, asphere |
| 18 | -9.6325 | 0.4772 | 1.62 / 23.5 | 17 in the patent, element 9, asphere |
| 19 | -8.4583 | 0.3949 | air | 18 in the patent, asphere |
| 20 | -3.3031 | 0.45 | 1.55 / 56.1 | 19 in the patent, element 10, asphere |
| 21 | 19.9802 | 0.238 | air | 20 in the patent, asphere |
| 22 | infinity | 0.21 | 1.52 / 64.2 | 21 in the patent |
| 23 | infinity | 0.3839 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2893 | -0.00032732 | -3.4634e-05 | -0.00031192 | 0.0001656 | -6.8688e-05 | 1.5288e-05 | -1.7439e-06 | 6.7169e-08 | 2.2025e-09 |
| 3 | -42.8504 | 0.0094112 | -0.0067439 | 0.0027151 | -0.0011564 | 0.00038137 | -7.8035e-05 | 8.6003e-06 | -3.7757e-07 | -8.7095e-10 |
| 4 | -86.596 | -0.0036381 | -0.00057381 | 0.00067747 | -0.00033139 | 0.00013664 | -4.0732e-05 | 6.2249e-06 | -3.0714e-07 | -8.019e-09 |
| 5 | 57.9488 | 0.0019139 | 0.0036243 | -0.0099567 | 0.0094693 | -0.0050029 | 0.0016188 | -0.0003176 | 3.4532e-05 | -1.5962e-06 |
| 6 | 0 | 0.013107 | -0.0029012 | -0.0085015 | 0.0094324 | -0.00494 | 0.0015396 | -0.00027341 | 2.22e-05 | 7.3976e-08 |
| 7 | 0 | -0.017759 | 0.0038798 | -0.0053976 | 0.0039826 | -0.0016329 | 0.00045123 | -8.4617e-05 | 1.1452e-05 | -1.2135e-06 |
| 8 | -0.6768 | -0.016808 | 0.0077303 | -0.0074001 | 0.0049975 | -0.002445 | 0.00083369 | -0.00017679 | 2.0891e-05 | -1.0656e-06 |
| 9 | 25.5149 | -0.0090786 | -0.00055934 | -0.00063296 | -9.3397e-07 | -0.00010539 | 0.0001463 | -5.3955e-05 | 8.8618e-06 | -6.0005e-07 |
| 10 | -18.794 | -0.026759 | -0.00090088 | 0.0025464 | -0.0024981 | 0.0017097 | -0.00056595 | 8.993e-05 | -5.8711e-06 | 7.8481e-09 |
| 11 | -89.8159 | 7.11e-05 | -0.011551 | 0.011281 | -0.007696 | 0.0039655 | -0.0012715 | 0.00024007 | -2.4965e-05 | 1.119e-06 |
| 12 | 7.8059 | 0.0025009 | 0.00072031 | 0.0012004 | -0.0010521 | 0.00015082 | 0.00011962 | -5.8991e-05 | 1.0293e-05 | -6.4914e-07 |
| 13 | 2.1425 | -0.010469 | 0.005943 | 0.0082325 | -0.0092208 | 0.0043815 | -0.0011772 | 0.00018457 | -1.5754e-05 | 5.6489e-07 |
| 14 | -99 | -0.016738 | -0.012443 | 0.020033 | -0.013986 | 0.0055039 | -0.0013051 | 0.00018477 | -1.4292e-05 | 4.5904e-07 |
| 15 | -1.5974 | 0.0061139 | -0.032754 | 0.023686 | -0.010774 | 0.003065 | -0.0005401 | 5.6646e-05 | -3.1678e-06 | 7.0152e-08 |
| 16 | -99 | 0.01768 | -0.02755 | 0.01347 | -0.0041508 | 0.0006796 | -3.1688e-05 | -6.5826e-06 | 1.0224e-06 | -4.2547e-08 |
| 17 | 29.9941 | 0.02864 | -0.02995 | 0.013173 | -0.0038485 | 0.00076126 | -9.9407e-05 | 8.1271e-06 | -3.7396e-07 | 7.3517e-09 |
| 18 | 2.2324 | 0.047783 | -0.043416 | 0.012869 | -0.0018726 | 0.0001239 | 8.8845e-08 | -5.3692e-07 | 3.1258e-08 | -6.0246e-10 |
| 19 | 1.5922 | 0.049903 | -0.03363 | 0.0096476 | -0.0015296 | 0.00014359 | -7.8984e-06 | 2.2867e-07 | -2.2721e-09 | -1.6925e-11 |
| 20 | -2.0489 | 0.025819 | -0.010575 | 0.0020076 | -0.00020782 | 1.2941e-05 | -4.9773e-07 | 1.1526e-08 | -1.4597e-10 | 7.6353e-13 |
| 21 | 10.6297 | 0.00095299 | -0.0022407 | 0.00046007 | -5.5604e-05 | 4.2778e-06 | -2.048e-07 | 5.8547e-09 | -9.1165e-11 | 5.9347e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.29 | mm | 0.12 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 7.189 mm and the patent prints 7.29. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- Real rays focus within 0.002 mm in the inner 60 % of the pupil; at its edge the aspheric series no
  longer holds and leaves a blur of 0.1 mm.
