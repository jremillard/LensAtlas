# Miniature camera lens, 7 elements, 6.65 mm

- lens: US11598934B2/table-7
- source: US11598934B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.65
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including seven lenses of +−++−+−, +−+−−+−, +−−+−+−, +−−−−+−or +−+−++− refractive powers".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.65 mm, with a half field of 43.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: 0.7086 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3243 | 0.9284 | 1.55 / 56.1 | element 1, Forbes Qcon |
| 2 | 9.0273 | 0.0888 | air | Forbes Qcon |
| 3 | 13.5085 | 0.31 | 1.68 / 19.2 | element 2, Forbes Qcon |
| 4 | 5.5687 | 0.3603 | air | Forbes Qcon |
| 5 | 37.1559 | 0.31 | 1.68 / 19.2 | element 3, Forbes Qcon |
| 6 | 28.5223 | 0.177 | air | Forbes Qcon |
| 7 | 21.3799 | 0.46 | 1.55 / 56.1 | element 4, Forbes Qcon |
| 8 | 283.5504 | 0.6414 | air | Forbes Qcon |
| 9 | 17.7427 | 0.48 | 1.57 / 37.3 | element 5, Forbes Qcon |
| 10 | 12.2459 | 0.5226 | air | Forbes Qcon |
| 11 | 4.5336 | 0.7705 | 1.55 / 56.1 | element 6, Forbes Qcon |
| 12 | -70.1796 | 0.8514 | air | Forbes Qcon |
| 13 | -2.9548 | 0.61 | 1.54 / 55.7 | element 7, Forbes Qcon |
| 14 | 11.2339 | 0.2941 | air | Forbes Qcon |
| 15 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.4656 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.47 | 2.17E-04 | 0.003663 | -0.0055 | 0.005718 | -0.0037488 | 0.001532 | -3.8E-04 | 5.16E-05 | -3.1531E-06 |
| 2 | 0 | 21.2127 | -0.01167 | 0.005293 | 0.008154 | -0.01664 | 0.015401 | -0.0087 | 0.003 | -5.7E-04 | 4.6068E-05 |
| 3 | 0 | 14.21 | -0.01634 | 0.018639 | -0.00614 | 6.86E-04 | -8.5322E-04 | 0.001526 | -8.6E-04 | 2.24E-04 | -2.2691E-05 |
| 4 | 0 | 4.8259 | -0.00188 | 0.012876 | -5.1E-04 | -0.01101 | 0.01685 | -0.0139 | 0.007059 | -0.002 | 2.4541E-04 |
| 5 | 0 | 183.82 | -0.02068 | 0.006427 | -0.00179 | -0.01669 | 0.034031 | -0.03304 | 0.017728 | -0.005 | 5.7795E-04 |
| 6 | 0 | 82.779 | -0.02696 | 0.016263 | -0.01317 | 0.002139 | 0.010387 | -0.01257 | 0.006923 | -0.00188 | 2.0141E-04 |
| 7 | 0 | 42.33 | -0.03469 | 0.00607 | 0.01012 | -0.03172 | 0.03822 | -0.02538 | 0.009716 | -0.00198 | 1.6494E-04 |
| 8 | 0 | 84.6167 | -0.03066 | 0.011282 | -0.01774 | 0.01921 | -0.014952 | 0.00767 | -0.00243 | 4.28E-04 | -3.1736E-05 |
| 9 | 0 | 71.57 | -0.03763 | 0.002374 | 0.004891 | -0.00447 | 0.0012266 | 4.08E-05 | -9.6E-05 | 1.99E-05 | -1.3309E-06 |
| 10 | 0 | 28.7632 | 0.04812 | 0.003634 | 0.004891 | -0.00344 | 0.001041 | -1.6E-04 | 1.18E-05 | -3.3E-07 | -1.7683E-09 |
| 11 | 0 | 7.83 | -0.01358 | -0.01179 | 0.00554 | -0.0017 | 3.1843E-04 | -3.5E-05 | 2.17E-06 | -7.3E-08 | 1.0091E-09 |
| 12 | 0 | 99 | 0.019937 | -0.01703 | 0.005113 | -0.00106 | 1.5601E-04 | -1.5E-05 | 8.67E-07 | -2.8E-08 | 3.7167E-10 |
| 13 | 0 | 4.29 | -0.01839 | -0.001 | 0.001691 | -3.2E-04 | 3.0785E-05 | -1.7E-06 | 5.83E-08 | -1.1E-09 | 8.8962E-12 |
| 14 | 0 | 25.2182 | -0.02664 | 0.003898 | -1.2E-04 | -4.1E-05 | 6.3909E-06 | -4.5E-07 | 1.78E-08 | -3.7E-10 | 3.2448E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.65 | mm | 0.118 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.567 for 1.57 / 37.3 the focal length is 6.651 mm and the rays meet; with
  the printed ones it is 6.542 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints the letters of an ordinary power series (terms r^4, r^6 and so on), but with them
  no ray comes through. As Forbes Qcon terms, with the printed effective radius of each surface as
  normalization radius, the rays meet at the printed image plane. So the terms are read that way.
