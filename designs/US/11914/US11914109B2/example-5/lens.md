# Miniature camera lens, 6 elements, 6 mm, f/1.31

- lens: US11914109B2/example-5
- source: US11914109B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.31
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group
including six lenses of ++−+−−, ++−++−, ++−+−+ or −+−++− refractive powers". It has 6 elements and
12 aspheric surfaces. The focal length is 6 mm at f/1.31, with a half field of 23.9 degrees.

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
| 1 | infinity | -1.13 | air | 0 in the patent, stop |
| 2 | 2.6911 | 0.9462 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.8988 | 0.02 | air | 2 in the patent, asphere |
| 4 | 1.8097 | 1.1849 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | 13.0047 | 0.0698 | air | 4 in the patent, asphere |
| 6 | -9.2467 | 0.24 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 3.1685 | 0.2366 | air | 6 in the patent, asphere |
| 8 | 1.8123 | 0.2519 | 1.67 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 2.3258 | 1.1633 | air | 8 in the patent, asphere |
| 10 | -128.2001 | 0.5295 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 492.2046 | 0.3011 | air | 10 in the patent, asphere |
| 12 | 1.7626 | 0.3 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1.535 | 0.2501 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6966 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1245 | 0.0045486 | -0.018741 | 0.058852 | -0.11239 | 0.13841 | -0.11582 | 0.067978 | -0.028471 | 0.0085504 | -0.0018267 | 0.00027089 | -2.6498e-05 | 1.537e-06 | -4.0034e-08 |
| 3 | -0.2941 | -0.13421 | 0.3093 | -0.627 | 0.9029 | -0.92285 | 0.6803 | -0.36637 | 0.14503 | -0.042105 | 0.0088507 | -0.00131 | 0.00012939 | -7.6524e-06 | 2.0489e-07 |
| 4 | -0.9822 | -0.11918 | 0.2983 | -0.5947 | 0.8251 | -0.79516 | 0.5358 | -0.25177 | 0.080662 | -0.016413 | 0.0016211 | 8.9989e-05 | -4.7905e-05 | 5.5475e-06 | -2.3242e-07 |
| 5 | -75.9059 | 0.011562 | 0.18071 | -0.91519 | 2.6223 | -4.9174 | 6.1932 | -5.3719 | 3.2747 | -1.4166 | 0.43316 | -0.091637 | 0.012771 | -0.0010554 | 3.9195e-05 |
| 6 | -5.7494 | 0.012797 | 0.35854 | -1.3172 | 3.2015 | -5.438 | 6.4136 | -5.2773 | 3.0482 | -1.2336 | 0.344 | -0.063488 | 0.0071269 | -0.00040087 | 5.7332e-06 |
| 7 | 0.5807 | -0.11032 | 0.50763 | -1.4307 | 3.3945 | -6.3693 | 9.1289 | -9.9782 | 8.3904 | -5.4547 | 2.7121 | -0.99475 | 0.25107 | -0.038382 | 0.0026356 |
| 8 | -0.0292 | -0.16551 | -0.1369 | 2.0712 | -10.93 | 36.136 | -82.043 | 132.5 | -154.58 | 130.57 | -79.046 | 33.413 | -9.3582 | 1.5595 | -0.117 |
| 9 | 0.785 | -0.072333 | 0.020327 | -0.38865 | 3.1727 | -14.165 | 40.328 | -77.792 | 104.69 | -99.333 | 66.095 | -30.135 | 8.9481 | -1.555 | 0.1196 |
| 10 | -99 | -0.035644 | -0.066791 | 0.6221 | -2.4268 | 5.7129 | -9.031 | 10.013 | -7.94 | 4.5251 | -1.8377 | 0.51865 | -0.096622 | 0.010677 | -0.00052974 |
| 11 | 99 | -0.21074 | 0.46303 | -1.0384 | 1.9305 | -2.8623 | 3.2902 | -2.8825 | 1.899 | -0.92713 | 0.32866 | -0.081901 | 0.013564 | -0.0013377 | 5.9368e-05 |
| 12 | -14.1928 | -0.20621 | -0.13115 | 0.84246 | -1.864 | 2.6429 | -2.6077 | 1.8421 | -0.94255 | 0.34963 | -0.093009 | 0.017282 | -0.0021283 | 0.00015602 | -5.1511e-06 |
| 13 | -1 | -0.4 | 0.30917 | -0.13055 | -0.13097 | 0.32822 | -0.3465 | 0.23269 | -0.10806 | 0.035588 | -0.0083126 | 0.0013487 | -0.00014468 | 9.2351e-06 | -2.6571e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.17 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.851 mm and the patent prints 6.00. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The aspheric terms go to the 30th order and are printed with five digits. Real rays focus within
  0.004 mm in the inner 60 % of the pupil; at its edge the rounding of the terms leaves a larger
  blur.
