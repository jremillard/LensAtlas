# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11971522B2/embodiment-7
- source: US11971522B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including six lenses of +−++−−, +−+−+−, +−−+−−, +−+++−, or +−++−+ refractive powers". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half field of 17.5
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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | 0 in the patent, stop |
| 2 | 2.0903 | 0.8051 | 1.53 / 56 | 1 in the patent, element 1, asphere |
| 3 | -7.3319 | 0.2601 | air | 2 in the patent, asphere |
| 4 | -1144.6615 | 0.2 | 1.61 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | 2.1186 | 0.0845 | air | 4 in the patent, asphere |
| 6 | 2.9131 | 0.7584 | 1.53 / 56 | 5 in the patent, element 3, asphere |
| 7 | 5.5995 | 1.3054 | air | 6 in the patent, asphere |
| 8 | -3.3793 | 0.2274 | 1.53 / 56 | 7 in the patent, element 4, asphere |
| 9 | -1.542 | 0.05 | air | 8 in the patent, asphere |
| 10 | -5.5238 | 0.3431 | 1.61 / 26.6 | 9 in the patent, element 5, asphere |
| 11 | -4.7759 | 0.1097 | air | 10 in the patent, asphere |
| 12 | -1.9117 | 0.2 | 1.53 / 56 | 11 in the patent, element 6, asphere |
| 13 | 70.548 | 0.4993 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.9471 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4918 | -0.0011674 | -0.051337 | 0.18088 | -0.38076 | 0.49266 | -0.39992 | 0.19858 | -0.055079 | 0.0065219 |
| 3 | -76.775 | -0.011072 | 0.057466 | -0.17319 | 0.27329 | -0.25576 | 0.14809 | -0.050768 | 0.008642 | -0.00039431 |
| 4 | -99 | -0.098576 | 0.53124 | -2.1092 | 4.5149 | -5.8731 | 4.8517 | -2.5088 | 0.74405 | -0.096638 |
| 5 | -4.5001 | -0.14637 | 1.2251 | -4.3874 | 8.5402 | -10.081 | 7.5945 | -3.704 | 1.1097 | -0.1581 |
| 6 | -2.1775 | -0.10722 | 0.75272 | -2.1517 | 3.1222 | -2.2496 | 0.50607 | 0.26054 | -0.1496 | 0.016012 |
| 7 | -55.1671 | -0.014791 | 0.00071389 | 0.024393 | -0.20195 | 0.49662 | -0.6486 | 0.47641 | -0.18604 | 0.029993 |
| 8 | 6.6958 | 0.12893 | -0.52903 | 1.5612 | -5.1936 | 12.369 | -18.603 | 16.288 | -7.5398 | 1.4267 |
| 9 | -16.8144 | 0.38108 | -0.66922 | -1.5632 | 8.1157 | -14.603 | 14.023 | -7.6095 | 2.2069 | -0.26706 |
| 10 | 16.0259 | 0.49741 | -1.0009 | -0.15428 | 3.5366 | -6.4223 | 5.8538 | -2.986 | 0.80639 | -0.089253 |
| 11 | -88.9138 | -0.54005 | 1.8928 | -4.2329 | 5.9661 | -5.6951 | 3.6839 | -1.5253 | 0.35803 | -0.035638 |
| 12 | -6.751 | -0.52596 | 2.0029 | -3.7023 | 4.1142 | -2.9723 | 1.4219 | -0.43413 | 0.076278 | -0.0058465 |
| 13 | 99 | -0.14191 | 0.49128 | -1.0109 | 1.24 | -0.97473 | 0.4925 | -0.15417 | 0.027244 | -0.0020814 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.12 | printed | lens table of Embodiment 7 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.45 | mm | 0.0276 | printed | lens table of Embodiment 7 in text.md |
| f_element3 | focal length of element 3 in air |  | 10.36 | mm | 0.0829 | printed | lens table of Embodiment 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.09 | mm | 0.0407 | printed | lens table of Embodiment 7 in text.md |
| f_element5 | focal length of element 5 in air |  | 49.03 | mm | 0.392 | printed | lens table of Embodiment 7 in text.md |
| f_element6 | focal length of element 6 in air |  | -3.48 | mm | 0.0278 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The focal lengths of the single lenses `f_element4`, `f_element6` differ from the table by up to
  0.8 %, because the indices are printed with two decimals only. With indices inside this rounding,
  the same for all lenses of this maker, they follow within 0.5 %.
- Focal length: the table gives 6.183 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
