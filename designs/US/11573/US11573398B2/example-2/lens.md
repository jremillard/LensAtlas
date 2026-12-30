# Miniature camera lens, 6 elements, 5.53 mm, f/1.89

- lens: US11573398B2/example-2
- source: US11573398B2
- example: Example 2, in text.md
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
| 1 | infinity | -0.6281 | air | 0 in the patent, stop |
| 2 | 1.9353 | 0.9183 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.8587 | 0.1049 | air | 2 in the patent, asphere |
| 4 | 11.2489 | 0.3 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.2357 | 0.372 | air | 4 in the patent, asphere |
| 6 | 31.3579 | 0.4075 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -1110.72 | 0.3142 | air | 6 in the patent, asphere |
| 8 | 185.3384 | 0.37 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 47.8061 | 0.5194 | air | 8 in the patent, asphere |
| 10 | 15.0356 | 0.7947 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.1944 | 0.4786 | air | 10 in the patent, asphere |
| 12 | -1.3535 | 0.4996 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -41.5514 | 0.6301 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2957 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0519 | 0.00059478 | -0.0078233 | 0.028839 | -0.056611 | 0.065489 | -0.04611 | 0.019263 | -0.0043807 | 0.00041014 |
| 3 | -97.5379 | -0.025842 | 0.01353 | 0.063401 | -0.17194 | 0.22652 | -0.17839 | 0.083754 | -0.021569 | 0.0023407 |
| 4 | 61.5141 | -0.073453 | 0.09057 | -0.058698 | 0.04518 | -0.063493 | 0.070927 | -0.045834 | 0.015706 | -0.0022187 |
| 5 | 2.9043 | -0.033173 | 0.024386 | 0.23293 | -0.91699 | 1.9694 | -2.5852 | 2.0379 | -0.88204 | 0.16124 |
| 6 | 57.9145 | -0.062444 | -0.019188 | 0.21211 | -0.81849 | 1.7048 | -2.1464 | 1.6209 | -0.67825 | 0.12124 |
| 7 | 98 | -0.082741 | 0.052851 | -0.096279 | 0.11885 | -0.10691 | 0.056755 | -0.011427 | -0.0030364 | 0.0014238 |
| 8 | 48.75 | -0.12602 | 0.10124 | -0.16658 | 0.22685 | -0.22444 | 0.14916 | -0.062229 | 0.014694 | -0.0015011 |
| 9 | 0 | -0.1201 | 0.086698 | -0.10382 | 0.10159 | -0.068863 | 0.031018 | -0.00867 | 0.0013539 | -9.0512e-05 |
| 10 | -79.9737 | -0.05098 | 0.0012144 | 0.0063664 | -0.011495 | 0.0078576 | -0.0028662 | 0.00058278 | -5.9763e-05 | 2.2846e-06 |
| 11 | -0.8121 | 0.014472 | -0.017712 | 0.017262 | -0.011178 | 0.0045508 | -0.0010917 | 0.00015063 | -1.1134e-05 | 3.4342e-07 |
| 12 | -3.0506 | -0.035276 | 0.012301 | -0.0021766 | 0.00070566 | -0.00019726 | 3.0813e-05 | -2.6596e-06 | 1.2075e-07 | -2.2688e-09 |
| 13 | 95.3686 | 0.013558 | -0.014511 | 0.0062181 | -0.0017193 | 0.00030518 | -3.456e-05 | 2.3975e-06 | -9.1918e-08 | 1.4796e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.14 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.406 mm and the patent prints 5.53. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
