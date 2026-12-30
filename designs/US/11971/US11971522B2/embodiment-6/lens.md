# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11971522B2/embodiment-6
- source: US11971522B2
- example: Embodiment 6, in text.md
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | 0 in the patent, stop |
| 2 | 2.1134 | 0.7262 | 1.53 / 56 | 1 in the patent, element 1, asphere |
| 3 | -971.5254 | 0.2023 | air | 2 in the patent, asphere |
| 4 | 2.3939 | 0.2 | 1.61 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | 1.1957 | 0.1388 | air | 4 in the patent, asphere |
| 6 | 2.1671 | 0.9196 | 1.53 / 56 | 5 in the patent, element 3, asphere |
| 7 | 4.8615 | 1.2952 | air | 6 in the patent, asphere |
| 8 | -3.1867 | 0.2768 | 1.53 / 56 | 7 in the patent, element 4, asphere |
| 9 | -1.5028 | 0.0682 | air | 8 in the patent, asphere |
| 10 | -5.3365 | 0.3579 | 1.61 / 26.6 | 9 in the patent, element 5, asphere |
| 11 | 3.5997 | 0.1486 | air | 10 in the patent, asphere |
| 12 | -3.7898 | 0.2 | 1.53 / 56 | 11 in the patent, element 6, asphere |
| 13 | -3.8321 | 0.4042 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.922189 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4738 | -0.0020049 | -0.045466 | 0.14501 | -0.28788 | 0.35407 | -0.27422 | 0.13061 | -0.035107 | 0.0040922 |
| 3 | 99 | -0.0086527 | 0.022551 | -0.041579 | 0.032176 | 0.0024373 | -0.022906 | 0.017233 | -0.0058825 | 0.0008572 |
| 4 | -18.8044 | -0.063325 | 0.056282 | -0.051178 | -0.12182 | 0.38401 | -0.44585 | 0.26071 | -0.074402 | 0.0079397 |
| 5 | -3.9965 | -0.04335 | 0.20901 | -0.42662 | 0.42005 | -0.24039 | 0.29307 | -0.47503 | 0.34847 | -0.089362 |
| 6 | -2.2809 | -0.025167 | 0.079916 | -0.11341 | 0.12669 | -0.3397 | 0.80193 | -0.9654 | 0.5555 | -0.12255 |
| 7 | -49.0265 | 0.0016399 | -0.037416 | 0.0042558 | 0.036265 | -0.034151 | -0.0019277 | 0.016909 | -0.0081753 | 0.00098372 |
| 8 | 5.7932 | 0.10884 | 0.13668 | -1.8279 | 1.541 | 5.7797 | -16.444 | 18.149 | -9.5501 | 1.979 |
| 9 | -23.6824 | 0.18172 | 1.837 | -10.026 | 22.065 | -27.758 | 21.365 | -9.9306 | 2.5595 | -0.28114 |
| 10 | 15.1616 | 0.4245 | -0.53109 | -0.10037 | -0.10282 | 2.0025 | -3.3954 | 2.5486 | -0.93274 | 0.13607 |
| 11 | -99 | -0.31098 | 0.25522 | -0.18107 | 0.0067452 | 0.25792 | -0.37437 | 0.24315 | -0.076603 | 0.0095144 |
| 12 | -1.4322 | -0.077703 | -0.69067 | 2.3644 | -3.3411 | 2.6627 | -1.2857 | 0.37468 | -0.060901 | 0.0042515 |
| 13 | -91.7492 | -0.082185 | -0.19686 | 0.95345 | -1.5238 | 1.3137 | -0.67857 | 0.21077 | -0.036331 | 0.0026672 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.12 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.95 | mm | 0.0316 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.16 | mm | 0.0333 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.55 | mm | 0.0524 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.04 | mm | 0.0403 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -3.46 | mm | 0.0277 | printed | lens table of Embodiment 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 997.53 | mm | 7.98 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 6.185 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal length of the single lens `f_element6` differs from the table by 1.8 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
