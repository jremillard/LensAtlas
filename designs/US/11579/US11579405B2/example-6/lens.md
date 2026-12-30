# Miniature camera lens, 7 elements, 9.03 mm, f/2

- lens: US11579405B2/example-6
- source: US11579405B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.03
- f_number: 2
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 9.03 mm at f/2, with a half
field of 41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.962 | air | 0 in the patent, stop |
| 2 | 3.0803 | 1.1292 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 13.2493 | 0.2522 | air | 2 in the patent, asphere |
| 4 | 23.2788 | 0.4507 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 7.6437 | 0.3892 | air | 4 in the patent, asphere |
| 6 | 15.0629 | 0.4 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 20.5668 | 0.4103 | air | 6 in the patent, asphere |
| 8 | 331.1218 | 0.4307 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 25.4028 | 0.5305 | air | 8 in the patent, asphere |
| 10 | 17.9065 | 0.7388 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 20.4586 | 0.9104 | air | 10 in the patent, asphere |
| 12 | 6.1564 | 0.9297 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -121.0868 | 1.6784 | air | 12 in the patent, asphere |
| 14 | -4.4112 | 0.6779 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 11.4105 | 0.5361 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.3259 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -4.6789 | 0.020376 | -0.0026179 | 0.0005077 | 2.5738e-05 | -7.0612e-05 | 2.9513e-05 | -6.5181e-06 | 7.7127e-07 | -3.9937e-08 |
| 3 | 15.5228 | -0.0017575 | 0.00076316 | -0.00095871 | 0.00080298 | -0.00042689 | 0.00014007 | -2.7639e-05 | 2.9961e-06 | -1.381e-07 |
| 4 | 71.7797 | 0.00037808 | 0.0012387 | -0.00034138 | 0.00028638 | -0.00017993 | 7.5165e-05 | -1.8327e-05 | 2.3944e-06 | -1.2876e-07 |
| 5 | 5.6527 | 0.0014843 | 0.00163 | -6.7376e-05 | -0.00024893 | 0.00041675 | -0.00027067 | 9.7327e-05 | -1.8343e-05 | 1.4455e-06 |
| 6 | 56.7579 | -0.0073318 | -0.00019947 | 0.00014781 | -0.00040028 | 0.00036721 | -0.00017853 | 4.8358e-05 | -6.8046e-06 | 3.6259e-07 |
| 7 | 98.979 | -0.0077452 | 0.0020604 | -0.0027312 | 0.0021067 | -0.0011206 | 0.00039727 | -9.1893e-05 | 1.2501e-05 | -7.846e-07 |
| 8 | 51.7163 | -0.021553 | 0.0043468 | -0.0040015 | 0.0023906 | -0.0011597 | 0.00041758 | -0.00010254 | 1.4813e-05 | -9.3271e-07 |
| 9 | 32.7294 | -0.024261 | 0.0083101 | -0.0066586 | 0.0039075 | -0.0016644 | 0.00048278 | -8.8894e-05 | 9.3334e-06 | -4.1968e-07 |
| 10 | 29.3212 | -0.020046 | 0.006078 | -0.0018679 | 0.00037205 | -5.2012e-05 | 4.5805e-06 | -1.5554e-07 | -5.5113e-09 | 3.7086e-10 |
| 11 | -71.8662 | -0.020802 | 0.0052419 | -0.0010476 | 0.00014558 | -1.4492e-05 | 1.0501e-06 | -4.9506e-08 | 1.2292e-09 | -1.1612e-11 |
| 12 | -3.056 | -0.010249 | 0.00010802 | 0.00016066 | -4.1776e-05 | 5.7766e-06 | -6.1101e-07 | 4.3825e-08 | -1.6871e-09 | 2.5725e-11 |
| 13 | 92.0059 | -0.0012066 | -0.0011167 | 0.00024827 | -1.798e-05 | -9.571e-07 | 2.2738e-07 | -1.4092e-08 | 3.8902e-10 | -4.1126e-12 |
| 14 | -4.8845 | -0.022112 | 0.0037542 | -0.00031779 | 1.679e-05 | -5.8228e-07 | 1.3252e-08 | -1.9025e-10 | 1.5559e-12 | -5.4904e-15 |
| 15 | -96.0167 | -0.01238 | 0.0017041 | -0.00012769 | 5.0631e-06 | -7.6841e-08 | -1.6929e-09 | 9.4388e-11 | -1.5397e-12 | 8.9542e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.03 | mm | 0.28 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 8.786 mm and the patent prints 9.03. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
