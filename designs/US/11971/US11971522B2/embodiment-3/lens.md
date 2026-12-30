# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11971522B2/embodiment-3
- source: US11971522B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 18.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including six lenses of +−++−−, +−+−+−, +−−+−−, +−+++−, or +−++−+ refractive powers". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half field of 18.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | 0 in the patent, stop |
| 2 | 2.1229 | 0.7174 | 1.53 / 56 | 1 in the patent, element 1, asphere |
| 3 | -471.1521 | 0.2063 | air | 2 in the patent, asphere |
| 4 | 3.0232 | 0.2 | 1.61 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | 1.2732 | 0.1168 | air | 4 in the patent, asphere |
| 6 | 2.0184 | 0.9046 | 1.53 / 56 | 5 in the patent, element 3, asphere |
| 7 | 5.282 | 1.2799 | air | 6 in the patent, asphere |
| 8 | -3.1891 | 0.2 | 1.53 / 56 | 7 in the patent, element 4, asphere |
| 9 | -3.2783 | 0.1353 | air | 8 in the patent, asphere |
| 10 | 5.8282 | 0.3 | 1.61 / 26.6 | 9 in the patent, element 5, asphere |
| 11 | 16.9852 | 0.1479 | air | 10 in the patent, asphere |
| 12 | -4.5222 | 0.2 | 1.53 / 56 | 11 in the patent, element 6, asphere |
| 13 | 11.2153 | 0.4669 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.9148 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4677 | -0.0066986 | -0.02529 | 0.082769 | -0.16818 | 0.20896 | -0.16355 | 0.078833 | -0.021431 | 0.0025205 |
| 3 | -99 | -0.0063042 | 0.031756 | -0.085286 | 0.12199 | -0.11439 | 0.073554 | -0.03062 | 0.0071133 | -0.0006471 |
| 4 | -20.3839 | -0.097117 | 0.21923 | -0.57536 | 1.0044 | -1.2161 | 1.0223 | -0.56425 | 0.18116 | -0.025309 |
| 5 | -3.891 | -0.04437 | 0.35605 | -1.3066 | 3.1039 | -5.1406 | 5.7191 | -3.9902 | 1.5589 | -0.25833 |
| 6 | -2.3329 | -0.020935 | 0.17334 | -0.7147 | 1.9935 | -3.7639 | 4.545 | -3.3178 | 1.3265 | -0.22217 |
| 7 | -52.295 | 0.00021389 | -0.037098 | 0.0033441 | 0.075947 | -0.19638 | 0.2674 | -0.2133 | 0.093102 | -0.017139 |
| 8 | 5.9964 | 0.28154 | -1.1295 | 2.2975 | -3.0167 | 1.2889 | 1.9937 | -3.3952 | 2.0594 | -0.4675 |
| 9 | -18.6165 | 0.59088 | -2.4013 | 5.8994 | -9.8106 | 10.813 | -7.7821 | 3.5269 | -0.91371 | 0.10294 |
| 10 | -99 | 0.31769 | -1.3344 | 2.6511 | -3.3105 | 2.5262 | -1.1027 | 0.22536 | -0.0026145 | -0.0041749 |
| 11 | -89.6703 | -0.094332 | -0.045138 | -0.17765 | 0.8361 | -1.3739 | 1.2005 | -0.59313 | 0.15612 | -0.017 |
| 12 | -5.5553 | -0.30859 | 0.66574 | -0.85328 | 0.8668 | -0.66078 | 0.34181 | -0.10997 | 0.019699 | -0.0015007 |
| 13 | -83.6612 | -0.24415 | 0.45418 | -0.51055 | 0.37065 | -0.17514 | 0.050009 | -0.0070094 | 0.00013583 | 4.506e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.12 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.96 | mm | 0.0317 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.75 | mm | 0.03 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 5.58 | mm | 0.0446 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | -1001.23 | mm | 8.01 | printed | lens table of Embodiment 3 in text.md |
| f_element5 | focal length of element 5 in air |  | 14.34 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.01 | mm | 0.0481 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 6.182 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal length of the single lens `f_element4` differs from the table by 1.1 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
