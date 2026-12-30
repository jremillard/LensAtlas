# Miniature camera lens, 10 elements, 7.4 mm, f/1.6

- lens: US11927728B2/example-4
- source: US11927728B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.4
- f_number: 1.6
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.4 mm at f/1.6, with a half field of
38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7133 | air | 0 in the patent, stop |
| 2 | 3.327 | 0.8217 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 6.7413 | 0.1236 | air | 2 in the patent, asphere |
| 4 | 8.8309 | 0.32 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 45.8714 | 0.0522 | air | 4 in the patent, asphere |
| 6 | -86.5789 | 0.32 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 6.2309 | 0.1718 | air | 6 in the patent, asphere |
| 8 | 3.555 | 0.9277 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 12.1665 | 0.4045 | air | 8 in the patent, asphere |
| 10 | 6.9866 | 0.32 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 5.9694 | 0.5223 | air | 10 in the patent, asphere |
| 12 | -7.6704 | 0.4675 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -4.5611 | 0.05 | air | 12 in the patent, asphere |
| 14 | -33.0555 | 0.6722 | 1.68 / 19.2 | 13 in the patent, element 7, asphere |
| 15 | -23.5263 | 0.4174 | air | 14 in the patent, asphere |
| 16 | -25.8668 | 0.7437 | 1.67 / 20.4 | 15 in the patent, element 8, asphere |
| 17 | -19.3017 | 0.6296 | air | 16 in the patent, asphere |
| 18 | -6.2741 | 0.45 | 1.62 / 23.5 | 17 in the patent, element 9, asphere |
| 19 | -7.6158 | 0.2068 | air | 18 in the patent, asphere |
| 20 | -3.9665 | 0.45 | 1.55 / 56.1 | 19 in the patent, element 10, asphere |
| 21 | 19.6817 | 0.2365 | air | 20 in the patent, asphere |
| 22 | infinity | 0.21 | 1.52 / 64.2 | 21 in the patent |
| 23 | infinity | 0.3825 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3874 | -0.00013591 | -0.00045522 | 4.7206e-05 | -9.5739e-05 | 2.9058e-05 | -6.3414e-06 | 6.4236e-07 | 4.065e-08 | -8.569e-09 |
| 3 | -50.4568 | 0.0069469 | -0.007317 | 0.0069917 | -0.0052574 | 0.0023602 | -0.00063869 | 0.00010304 | -9.0952e-06 | 3.3599e-07 |
| 4 | -98.9516 | -0.011063 | 0.00028672 | 0.0097126 | -0.0097464 | 0.0050286 | -0.0015462 | 0.00028016 | -2.7411e-05 | 1.1146e-06 |
| 5 | 56.0146 | -0.0063331 | -0.0038851 | 0.012855 | -0.011052 | 0.0053833 | -0.0016361 | 0.00030222 | -3.0723e-05 | 1.3113e-06 |
| 6 | -97.4225 | 0.031649 | -0.03976 | 0.032508 | -0.018314 | 0.0070506 | -0.0017689 | 0.00027693 | -2.4625e-05 | 9.4453e-07 |
| 7 | -33.5903 | 0.027001 | -0.039033 | 0.029555 | -0.015281 | 0.0056112 | -0.0013649 | 0.00020865 | -1.8573e-05 | 7.451e-07 |
| 8 | -0.1161 | -0.01194 | -0.0027778 | 0.0011729 | 0.0011853 | -0.001367 | 0.00067773 | -0.00017892 | 2.4489e-05 | -1.3761e-06 |
| 9 | 31.0303 | -0.012882 | 0.00030885 | -0.0013398 | 0.00069533 | -0.00027175 | 0.00015531 | -5.937e-05 | 1.1466e-05 | -8.9129e-07 |
| 10 | -15.7602 | -0.023828 | -0.0027696 | 0.0025111 | -0.0026696 | 0.0024516 | -0.0010579 | 0.00023156 | -2.5192e-05 | 1.0323e-06 |
| 11 | -42.2956 | 0.0066359 | -0.015912 | 0.013047 | -0.0092985 | 0.0054445 | -0.0020219 | 0.00044386 | -5.3196e-05 | 2.6947e-06 |
| 12 | -3.9611 | 0.0030597 | 0.0044991 | 0.0015423 | -0.0042106 | 0.0026521 | -0.00085572 | 0.00014782 | -1.2327e-05 | 3.407e-07 |
| 13 | -0.0115 | -0.0042062 | 0.016292 | -0.0056275 | -0.0012328 | 0.0018798 | -0.00072146 | 0.00013239 | -1.1573e-05 | 3.6519e-07 |
| 14 | 97.0407 | -0.013764 | 0.0046471 | -0.0030598 | 0.00085829 | -0.00018934 | 0.00010835 | -4.2848e-05 | 7.4726e-06 | -4.7321e-07 |
| 15 | 60.9149 | -0.0018385 | -0.014978 | 0.0084878 | -0.0031889 | 0.00074405 | -8.7405e-05 | 7.3467e-07 | 8.5122e-07 | -5.7807e-08 |
| 16 | -98.9929 | 0.0070756 | -0.019728 | 0.0082008 | -0.0021102 | 0.0002795 | 1.5849e-06 | -6.3042e-06 | 8.259e-07 | -3.4918e-08 |
| 17 | 29.6742 | 0.018842 | -0.018332 | 0.0067932 | -0.0015389 | 0.00023153 | -2.4526e-05 | 1.8043e-06 | -8.0973e-08 | 1.6112e-09 |
| 18 | 1.0471 | 0.031151 | -0.025436 | 0.0054898 | 6.5748e-05 | -0.00021898 | 3.9247e-05 | -3.2477e-06 | 1.3381e-07 | -2.2244e-09 |
| 19 | 1.4285 | 0.036283 | -0.022459 | 0.0054688 | -0.00064416 | 2.692e-05 | 1.8832e-06 | -2.7811e-07 | 1.2496e-08 | -2.018e-10 |
| 20 | -1.9889 | 0.013135 | -0.0033575 | 0.00029451 | 1.2561e-05 | -4.0406e-06 | 3.1172e-07 | -1.1934e-08 | 2.3382e-10 | -1.8755e-12 |
| 21 | 11.1954 | -0.007666 | 0.00097518 | -8.037e-05 | -3.7987e-06 | 1.1985e-06 | -8.8831e-08 | 3.1537e-09 | -5.5553e-11 | 3.8907e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.4 | mm | 0.14 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 7.276 mm and the patent prints 7.40. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
