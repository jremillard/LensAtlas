# Miniature camera lens, 6 elements, 5.53 mm, f/1.89

- lens: US11573398B2/example-3
- source: US11573398B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 1.89
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 5.53 mm at f/1.89, with a
half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6228 | air | 0 in the patent, stop |
| 2 | 1.9399 | 0.9142 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.9361 | 0.1053 | air | 2 in the patent, asphere |
| 4 | 11.0739 | 0.3 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.2009 | 0.378 | air | 4 in the patent, asphere |
| 6 | 35.7621 | 0.401 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 844.8421 | 0.3214 | air | 6 in the patent, asphere |
| 8 | 30.1778 | 0.37 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 22.6887 | 0.5241 | air | 8 in the patent, asphere |
| 10 | 14.7545 | 0.7931 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.2881 | 0.5008 | air | 10 in the patent, asphere |
| 12 | -1.3771 | 0.501 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -32.8303 | 0.6149 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2805 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.0282 | 0.0012951 | -0.0035104 | 0.015762 | -0.03246 | 0.039367 | -0.029264 | 0.013011 | -0.0031838 | 0.00032392 |
| 3 | -98.6762 | -0.027128 | 0.022283 | 0.030681 | -0.11328 | 0.16961 | -0.15047 | 0.079641 | -0.023134 | 0.0028362 |
| 4 | 59.9057 | -0.071588 | 0.085309 | -0.048256 | 0.017057 | -0.0094573 | 0.0080439 | -0.0029767 | -2.0257e-05 | 0.00018417 |
| 5 | 2.7399 | -0.033126 | 0.044181 | 0.11411 | -0.53561 | 1.2083 | -1.6349 | 1.3222 | -0.58634 | 0.10994 |
| 6 | 98.9974 | -0.062929 | -0.010857 | 0.17639 | -0.74212 | 1.6161 | -2.0959 | 1.6146 | -0.68425 | 0.12315 |
| 7 | -91.4248 | -0.082356 | 0.048956 | -0.083555 | 0.099145 | -0.090021 | 0.051014 | -0.012638 | -0.0016691 | 0.0011495 |
| 8 | -35.7906 | -0.12158 | 0.081975 | -0.10772 | 0.12084 | -0.10385 | 0.062719 | -0.023882 | 0.0049772 | -0.00042632 |
| 9 | 0 | -0.11733 | 0.076445 | -0.083828 | 0.079799 | -0.055318 | 0.026483 | -0.008001 | 0.0013484 | -9.5996e-05 |
| 10 | -78.4964 | -0.05209 | 0.00079491 | 0.0049153 | -0.0084682 | 0.0054755 | -0.0018918 | 0.00036774 | -3.5534e-05 | 1.1902e-06 |
| 11 | -0.7713 | 0.0034464 | -0.011622 | 0.012754 | -0.007775 | 0.0029073 | -0.00062919 | 7.6359e-05 | -4.7928e-06 | 1.1935e-07 |
| 12 | -2.9958 | -0.04686 | 0.02203 | -0.0055076 | 0.0012701 | -0.00024012 | 3.0442e-05 | -2.35e-06 | 9.9999e-08 | -1.8053e-09 |
| 13 | 65.2586 | 0.0085244 | -0.0088352 | 0.0034441 | -0.00089684 | 0.0001497 | -1.5818e-05 | 1.0145e-06 | -3.5485e-08 | 5.1086e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.14 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.406 mm and the patent prints 5.53. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
