# Miniature camera lens, 10 elements, 7.4 mm, f/1.6

- lens: US11927728B2/example-5
- source: US11927728B2
- example: Example 5, in text.md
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
| 1 | infinity | -0.7077 | air | 0 in the patent, stop |
| 2 | 3.34 | 0.8163 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 6.6085 | 0.1218 | air | 2 in the patent, asphere |
| 4 | 8.3534 | 0.32 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 30.8074 | 0.0523 | air | 4 in the patent, asphere |
| 6 | -333.3333 | 0.32 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 6.0344 | 0.1673 | air | 6 in the patent, asphere |
| 8 | 3.4911 | 0.9341 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 12.1455 | 0.4059 | air | 8 in the patent, asphere |
| 10 | 7.0816 | 0.32 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 6.2587 | 0.5571 | air | 10 in the patent, asphere |
| 12 | -7.5233 | 0.4978 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -4.1726 | 0.05 | air | 12 in the patent, asphere |
| 14 | -20.7623 | 0.6386 | 1.68 / 19.2 | 13 in the patent, element 7, asphere |
| 15 | -21.6852 | 0.3767 | air | 14 in the patent, asphere |
| 16 | -22.4689 | 0.7969 | 1.67 / 20.4 | 15 in the patent, element 8, asphere |
| 17 | -23.5826 | 0.6124 | air | 16 in the patent, asphere |
| 18 | -7.0425 | 0.45 | 1.62 / 23.5 | 17 in the patent, element 9, asphere |
| 19 | -7.9075 | 0.2242 | air | 18 in the patent, asphere |
| 20 | -3.8725 | 0.45 | 1.55 / 56.1 | 19 in the patent, element 10, asphere |
| 21 | 20.1224 | 0.2263 | air | 20 in the patent, asphere |
| 22 | infinity | 0.21 | 1.52 / 64.2 | 21 in the patent |
| 23 | infinity | 0.3722 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3953 | -0.00021989 | -0.0004728 | 8.236e-05 | -0.00012694 | 3.8769e-05 | -6.8951e-06 | 4.2789e-07 | 7.5916e-08 | -1.0039e-08 |
| 3 | -48.8265 | 0.0068474 | -0.0083447 | 0.0094428 | -0.0078178 | 0.0037618 | -0.001073 | 0.00018012 | -1.6431e-05 | 6.2725e-07 |
| 4 | -99 | -0.0076698 | -0.0047606 | 0.01556 | -0.014362 | 0.0072551 | -0.0021977 | 0.0003935 | -3.8213e-05 | 1.5494e-06 |
| 5 | -4.1589 | -0.0016184 | -0.016205 | 0.029326 | -0.023609 | 0.011098 | -0.0032291 | 0.00056995 | -5.5687e-05 | 2.3046e-06 |
| 6 | -99 | 0.035156 | -0.049906 | 0.047713 | -0.030438 | 0.012698 | -0.0033644 | 0.00054689 | -4.9845e-05 | 1.947e-06 |
| 7 | -30.6386 | 0.02514 | -0.037032 | 0.030102 | -0.016997 | 0.0067371 | -0.0017447 | 0.00028086 | -2.5916e-05 | 1.0558e-06 |
| 8 | -0.1913 | -0.013812 | -0.00085758 | 0.00042093 | 0.0012147 | -0.0012933 | 0.00064751 | -0.00017271 | 2.3767e-05 | -1.3382e-06 |
| 9 | 30.7204 | -0.013109 | 0.00073027 | -0.0017668 | 0.001164 | -0.00061121 | 0.00029257 | -8.9753e-05 | 1.4865e-05 | -1.036e-06 |
| 10 | -11.9346 | -0.023149 | -0.0023545 | 0.0023327 | -0.002229 | 0.0019067 | -0.00077038 | 0.000155 | -1.4941e-05 | 4.8084e-07 |
| 11 | -40.5803 | 0.0048175 | -0.013049 | 0.010895 | -0.007764 | 0.0045641 | -0.0016921 | 0.00037069 | -4.4505e-05 | 2.2684e-06 |
| 12 | -1.1674 | 0.0033286 | 0.004071 | -0.00067492 | -0.0014176 | 0.0010757 | -0.00034658 | 5.1953e-05 | -2.6347e-06 | -6.0349e-08 |
| 13 | -0.1369 | 0.014377 | -0.0078314 | 0.010466 | -0.0078593 | 0.0035673 | -0.00096492 | 0.00014717 | -1.1221e-05 | 3.0345e-07 |
| 14 | 66.7868 | 0.0023426 | -0.014246 | 0.0090737 | -0.0036843 | 0.00073397 | 4.7472e-05 | -5.4951e-05 | 1.006e-05 | -6.1595e-07 |
| 15 | 58.8107 | 0.0014592 | -0.017041 | 0.0077845 | -0.0018244 | 9.7097e-06 | 0.00012094 | -3.2683e-05 | 3.7094e-06 | -1.59e-07 |
| 16 | -99 | 0.009956 | -0.021356 | 0.0079215 | -0.0013149 | -0.00014369 | 0.00011394 | -2.2716e-05 | 2.0849e-06 | -7.4598e-08 |
| 17 | 32.1538 | 0.021147 | -0.020309 | 0.0077192 | -0.0018324 | 0.00029067 | -3.1889e-05 | 2.3469e-06 | -1.0251e-07 | 1.9637e-09 |
| 18 | 1.307 | 0.033491 | -0.025726 | 0.0046334 | 0.00042606 | -0.00027992 | 4.4267e-05 | -3.4299e-06 | 1.3441e-07 | -2.1352e-09 |
| 19 | 1.5769 | 0.036413 | -0.021638 | 0.0044892 | -0.00029955 | -3.2641e-05 | 7.6815e-06 | -6.0319e-07 | 2.2307e-08 | -3.2535e-10 |
| 20 | -1.9019 | 0.011755 | -0.0022808 | -5.0958e-05 | 6.9318e-05 | -9.3623e-06 | 6.0984e-07 | -2.184e-08 | 4.1437e-10 | -3.2693e-12 |
| 21 | 11.0882 | -0.007842 | 0.0011733 | -0.00011355 | -2.5444e-06 | 1.3392e-06 | -1.0536e-07 | 3.8569e-09 | -6.9572e-11 | 4.9875e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.4 | mm | 0.14 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 7.278 mm and the patent prints 7.40. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
