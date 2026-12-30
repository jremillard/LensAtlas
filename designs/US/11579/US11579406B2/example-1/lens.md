# Miniature camera lens, 8 elements, 6.61 mm, f/1.7

- lens: US11579406B2/example-1
- source: US11579406B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 1.7
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.61 mm at f/1.7, with a
half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7756 | air | 0 in the patent, stop |
| 2 | 2.6599 | 0.7887 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 7.2168 | 0.0564 | air | 2 in the patent, asphere |
| 4 | 6.6688 | 0.4244 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | 12.2129 | 0.0532 | air | 4 in the patent, asphere |
| 6 | 13.6306 | 0.24 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 4.9687 | 0.235 | air | 6 in the patent, asphere |
| 8 | 6.5081 | 0.3303 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 8.8113 | 0.5033 | air | 8 in the patent, asphere |
| 10 | -16.3522 | 0.5869 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -23.7083 | 0.4268 | air | 10 in the patent, asphere |
| 12 | 4.3549 | 0.4498 | 1.67 / 20.4 | 11 in the patent, element 6, asphere |
| 13 | 4.0353 | 0.4874 | air | 12 in the patent, asphere |
| 14 | 8.6827 | 0.6564 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | -5.3954 | 0.9307 | air | 14 in the patent, asphere |
| 16 | -5.5189 | 0.5545 | 1.54 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 4.22 | 0.293 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.5732 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2819 | -0.0027193 | -0.00016563 | -0.00024946 | -0.00013026 | 0.00025134 | -0.0001773 | 6.1027e-05 | -1.0617e-05 | 7.0263e-07 |  |  |  |  |  |
| 3 | 0 | 0.0043938 | -0.012181 | 0.015783 | -0.014808 | 0.0097826 | -0.0042431 | 0.0011354 | -0.0001688 | 1.058e-05 |  |  |  |  |  |
| 4 | 0 | 0.0079655 | -0.015219 | 0.017271 | -0.016195 | 0.011212 | -0.0051554 | 0.0014547 | -0.00022478 | 1.4456e-05 |  |  |  |  |  |
| 5 | 4.1633 | -0.0047311 | -0.02353 | 0.031067 | -0.021821 | 0.0096297 | -0.0028926 | 0.00062311 | -8.9816e-05 | 6.215e-06 |  |  |  |  |  |
| 6 | 38.7859 | -0.011076 | -0.011961 | 0.02989 | -0.024823 | 0.011812 | -0.0035659 | 0.00073498 | -0.00010306 | 7.3847e-06 |  |  |  |  |  |
| 7 | 1.5961 | -0.0053987 | 0.00087844 | 0.012776 | -0.013736 | 0.0059925 | -2.1682e-05 | -0.0010664 | 0.00040892 | -4.9152e-05 |  |  |  |  |  |
| 8 | 0.0442 | -0.012294 | 0.0076407 | -0.035161 | 0.065232 | -0.071674 | 0.048253 | -0.019428 | 0.0043084 | -0.00040311 |  |  |  |  |  |
| 9 | 12.0138 | -0.0084432 | -0.0012714 | -0.0018127 | 0.00030499 | 0.0019214 | -0.0019407 | 0.00091302 | -0.00019801 | 1.5858e-05 |  |  |  |  |  |
| 10 | 38.8082 | -0.016829 | 0.0033766 | -0.011572 | 0.01481 | -0.014238 | 0.0090997 | -0.0036193 | 0.00081069 | -7.6901e-05 |  |  |  |  |  |
| 11 | 0 | -0.030979 | 0.0056221 | 0.0029877 | -0.0079243 | 0.0055225 | -0.0020197 | 0.00040775 | -4.0368e-05 | 1.3516e-06 |  |  |  |  |  |
| 12 | 0 | -0.053135 | 0.012631 | -0.00019511 | -0.0011037 | 0.00013605 | 6.8931e-05 | -2.4351e-05 | 2.9955e-06 | -1.3244e-07 |  |  |  |  |  |
| 13 | -17.4654 | -0.016466 | -0.010407 | 0.01082 | -0.0046107 | 0.0010781 | -0.00014807 | 1.1726e-05 | -4.8119e-07 | 7.465e-09 |  |  |  |  |  |
| 14 | 0 | 0.016414 | -0.014212 | 0.004606 | -0.0010042 | 0.0001309 | -1.0422e-05 | 5.5569e-07 | -2.03e-08 | 3.7945e-10 |  |  |  |  |  |
| 15 | 0 | 0.041353 | -0.010117 | 0.0013243 | -0.00010385 | -7.2461e-06 | 3.0911e-06 | -3.3047e-07 | 1.5654e-08 | -2.8296e-10 |  |  |  |  |  |
| 16 | 0 | -0.012531 | -0.0028962 | 0.003408 | -0.0013143 | 0.00030525 | -4.6576e-05 | 4.8784e-06 | -3.6012e-07 | 1.895e-08 | -7.0819e-10 | 1.8389e-11 | -3.1573e-13 | 3.2255e-15 | -1.4854e-17 |
| 17 | -1 | -0.037247 | 0.0078421 | -0.0015447 | 0.00029376 | -5.6156e-05 | 9.2202e-06 | -1.1379e-06 | 1.0059e-07 | -6.2808e-09 | 2.7371e-10 | -8.1299e-12 | 1.567e-13 | -1.7656e-15 | 8.8226e-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.19 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.447 mm and the patent prints 6.61. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
