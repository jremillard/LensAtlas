# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11971522B2/embodiment-9
- source: US11971522B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 18.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including six lenses of +−++−−, +−+−+−, +−−+−−, +−+++−, or +−++−+ refractive powers". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half field of 18.9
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
- Half field: 18.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | 0 in the patent, stop |
| 2 | 2.1197 | 0.6912 | 1.53 / 56 | 1 in the patent, element 1, asphere |
| 3 | -107.9792 | 0.2047 | air | 2 in the patent, asphere |
| 4 | 3.8319 | 0.2 | 1.61 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | 1.4262 | 0.1316 | air | 4 in the patent, asphere |
| 6 | 2.0333 | 0.8 | 1.53 / 56 | 5 in the patent, element 3, asphere |
| 7 | 5.5172 | 1.3463 | air | 6 in the patent, asphere |
| 8 | -5.3432 | 0.2 | 1.53 / 56 | 7 in the patent, element 4, asphere |
| 9 | -1000 | 0.2503 | air | 8 in the patent, asphere |
| 10 | 3.4027 | 0.4481 | 1.61 / 26.6 | 9 in the patent, element 5, asphere |
| 11 | 7.4807 | 0.1126 | air | 10 in the patent, asphere |
| 12 | -6.5695 | 0.2 | 1.53 / 56 | 11 in the patent, element 6, asphere |
| 13 | 13.7096 | 0.3787 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.8266 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4536 | -0.006274 | -0.029049 | 0.10051 | -0.221 | 0.29702 | -0.25047 | 0.12889 | -0.036942 | 0.0045238 |
| 3 | 99 | -0.0024153 | 0.02959 | -0.1064 | 0.16338 | -0.14482 | 0.074027 | -0.016751 | -0.0010751 | 0.00087701 |
| 4 | -19.2386 | -0.10259 | 0.31608 | -0.9587 | 1.8054 | -2.2376 | 1.8494 | -0.97491 | 0.29385 | -0.038265 |
| 5 | -3.7801 | -0.065833 | 0.53611 | -1.9478 | 4.3724 | -6.6585 | 6.7852 | -4.3585 | 1.5796 | -0.24483 |
| 6 | -2.3934 | -0.032808 | 0.26236 | -0.96395 | 2.3237 | -3.888 | 4.2661 | -2.8733 | 1.0715 | -0.16887 |
| 7 | -38.9115 | -0.0079845 | 0.0060826 | -0.11227 | 0.35552 | -0.69251 | 0.83408 | -0.60234 | 0.23982 | -0.040459 |
| 8 | 6.6275 | 0.036756 | -0.22912 | 0.43409 | -0.91446 | 1.2821 | -1.3079 | 0.85225 | -0.28285 | 0.032211 |
| 9 | 99 | 0.052419 | -0.22188 | 0.54607 | -0.96446 | 1.14 | -0.96093 | 0.54351 | -0.17464 | 0.023303 |
| 10 | -70.7158 | 0.099372 | -0.68507 | 1.6339 | -3.0088 | 3.7197 | -2.8442 | 1.2524 | -0.28211 | 0.023845 |
| 11 | -99 | -0.19546 | 0.011651 | 0.18003 | -0.33942 | 0.37407 | -0.26609 | 0.11171 | -0.024543 | 0.0021622 |
| 12 | 0.5562 | -0.41249 | 0.85005 | -0.76322 | 0.40191 | -0.14829 | 0.044046 | -0.010191 | 0.0014959 | -9.778e-05 |
| 13 | -92.1219 | -0.28656 | 0.64718 | -0.70668 | 0.45574 | -0.18518 | 0.046294 | -0.0064961 | 0.00041128 | -4.7988e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.12 | printed | lens table of Embodiment 9 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.9 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.83 | mm | 0.0306 | printed | lens table of Embodiment 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 5.58 | mm | 0.0446 | printed | lens table of Embodiment 9 in text.md |
| f_element4 | focal length of element 4 in air |  | -10.06 | mm | 0.0805 | printed | lens table of Embodiment 9 in text.md |
| f_element5 | focal length of element 5 in air |  | 9.78 | mm | 0.0782 | printed | lens table of Embodiment 9 in text.md |
| f_element6 | focal length of element 6 in air |  | -8.29 | mm | 0.0663 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 6.183 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal length of the single lens `f_element3` differs from the table by 0.9 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
