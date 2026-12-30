# Miniature camera lens, 8 elements, 9.37 mm, f/2.09

- lens: US11947187B2/example-4
- source: US11947187B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.37
- f_number: 2.09
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 9.37 mm at f/2.09, with a
half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.1276 | air | 0 in the patent, stop |
| 2 | 2.7204 | 1.1763 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 11.3006 | 0.05 | air | 2 in the patent, asphere |
| 4 | 13.7681 | 0.3 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 5.4953 | 0.2973 | air | 4 in the patent, asphere |
| 6 | 9.2499 | 0.4129 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 10.5108 | 0.5312 | air | 6 in the patent, asphere |
| 8 | 52.7564 | 0.3 | 1.57 / 37.4 | 7 in the patent, element 4, asphere |
| 9 | 19.7772 | 0.1008 | air | 8 in the patent, asphere |
| 10 | 31.8482 | 0.3981 | 1.68 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 60.6281 | 0.7674 | air | 10 in the patent, asphere |
| 12 | 26.0239 | 0.3523 | 1.57 / 37.4 | 11 in the patent, element 6, asphere |
| 13 | 171.0992 | 0.9168 | air | 12 in the patent, asphere |
| 14 | 7.943 | 0.4409 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 22.0942 | 1.2897 | air | 14 in the patent, asphere |
| 16 | -3.8275 | 0.26 | 1.54 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | -12506.8849 | 0.5478 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.9223 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0471 | 9.6103e-05 | -4.732e-05 | -0.00020266 | 0.00039932 | -0.00031263 | 0.00013087 | -3.1277e-05 | 4.0422e-06 | -2.2426e-07 |
| 3 | 2.7422 | -0.010239 | 0.015477 | -0.011688 | 0.0048644 | -0.00079199 | -0.00011738 | 6.889e-05 | -1.029e-05 | 5.2833e-07 |
| 4 | 13.8781 | -0.0090721 | 0.019695 | -0.015845 | 0.0079049 | -0.0022367 | 0.00034345 | -2.7461e-05 | 1.6161e-06 | -1.1175e-07 |
| 5 | 2.0438 | -0.0020632 | 0.012868 | -0.013535 | 0.012134 | -0.007333 | 0.0030296 | -0.00077998 | 0.00010973 | -6.2663e-06 |
| 6 | 17.1092 | -0.0113 | 0.0052018 | -0.0024763 | 0.002478 | -0.0013581 | 0.00053858 | -0.00012457 | 1.2587e-05 | -1.906e-07 |
| 7 | 17.8435 | -0.0088119 | -0.00068544 | 0.0091122 | -0.012724 | 0.011097 | -0.0058345 | 0.001841 | -0.00032114 | 2.3933e-05 |
| 8 | 50 | -0.015046 | -0.0099608 | 0.0095103 | -0.0093695 | 0.0066731 | -0.003008 | 0.00082509 | -0.00012617 | 8.1304e-06 |
| 9 | -47.8833 | -0.024144 | 0.0075639 | -0.010057 | 0.0058564 | -0.0029812 | 0.0014922 | -0.00050246 | 8.8843e-05 | -6.3488e-06 |
| 10 | -64.1128 | -0.036693 | 0.018635 | -0.011725 | 0.0042998 | -0.0017409 | 0.00096646 | -0.0003575 | 6.4999e-05 | -4.5577e-06 |
| 11 | 50 | -0.033434 | 0.012968 | -0.0080609 | 0.0042363 | -0.0018952 | 0.00063092 | -0.0001378 | 1.6943e-05 | -8.6626e-07 |
| 12 | -44.6178 | -0.030698 | -0.0033056 | 0.0063605 | -0.0039667 | 0.0013339 | -0.00026317 | 3.035e-05 | -1.9325e-06 | 5.6372e-08 |
| 13 | 50 | -0.02834 | -0.0031925 | 0.0058107 | -0.0029548 | 0.00085344 | -0.00014501 | 1.4394e-05 | -7.7696e-07 | 1.7699e-08 |
| 14 | 1.4363 | -0.0033961 | -0.01432 | 0.0045617 | -0.00091938 | 0.00012595 | -1.0974e-05 | 5.786e-07 | -1.7005e-08 | 2.167e-10 |
| 15 | 23.7402 | 0.0126 | -0.016214 | 0.0047668 | -0.00089448 | 0.00011496 | -9.6905e-06 | 5.0221e-07 | -1.4361e-08 | 1.7196e-10 |
| 16 | -1.2183 | -0.0082838 | 0.0020027 | -0.000165 | 8.3793e-06 | -3.0996e-07 | 8.5305e-09 | -1.6304e-10 | 1.9756e-12 | -1.2495e-14 |
| 17 | 50 | -0.019062 | 0.0038956 | -0.00052563 | 4.7914e-05 | -3.0365e-06 | 1.3256e-07 | -3.7807e-09 | 6.2729e-11 | -4.5417e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.37 | mm | 0.19 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 9.208 mm and the patent prints 9.37. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
