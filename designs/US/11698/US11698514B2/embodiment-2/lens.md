# Miniature camera lens, 6 elements, 5.98 mm, f/2.28

- lens: US11698514B2/embodiment-2
- source: US11698514B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.98
- f_number: 2.28
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.98 mm at f/2.28, with a half field
of 23.4 degrees.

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
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6412 | air | 0 in the patent, stop |
| 2 | 1.5368 | 1.0871 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -11.2356 | 0.1076 | air | 2 in the patent, asphere |
| 4 | -8.2765 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.9769 | 0.597 | air | 4 in the patent, asphere |
| 6 | -5.7045 | 0.296 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -2.6652 | 0.0786 | air | 6 in the patent, asphere |
| 8 | -4.8303 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 5.66 | 0.579 | air | 8 in the patent, asphere |
| 10 | -8.899 | 0.3 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -16.7028 | 0.6 | air | 10 in the patent, asphere |
| 12 | -11.6636 | 0.4652 | 1.64 / 23.5 | 11 in the patent, element 6, asphere |
| 13 | 27.1515 | 0.1288 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6106 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.304 | 0.01191 | -0.019925 | 0.070712 | -0.11617 | 0.11196 | -0.059578 | 0.014304 | 0.00029731 | -0.00059498 |
| 3 | 25.4024 | -0.013916 | 0.17171 | -0.49899 | 1.0291 | -1.4865 | 1.4137 | -0.8338 | 0.2744 | -0.038241 |
| 4 | -35.5001 | -0.090432 | 0.32512 | -0.6526 | 0.92961 | -0.98113 | 0.76049 | -0.40874 | 0.13456 | -0.019881 |
| 5 | -64.026 | 0.031968 | 0.042168 | -0.11258 | 0.098104 | 0.0026443 | -0.13649 | 0.17892 | -0.10633 | 0.024418 |
| 6 | -19.2518 | -0.10635 | -0.066526 | 1.1299 | -5.4815 | 13.471 | -20.649 | 18.756 | -8.9421 | 1.6408 |
| 7 | -62.7484 | -0.50251 | 2.0813 | -5.8413 | 12.679 | -21.416 | 25.441 | -20.041 | 9.6268 | -2.15 |
| 8 | -45.515 | -0.40055 | 1.3281 | -2.2809 | 0.93103 | 5.2717 | -13.506 | 14.749 | -7.7505 | 1.5724 |
| 9 | -12.793 | -0.23633 | 0.58991 | -1.2181 | 2.0887 | -2.4513 | 1.9247 | -1.0235 | 0.35312 | -0.060772 |
| 10 | 0 | 0.0017685 | -0.054479 | 0.15736 | -0.3093 | 0.3878 | -0.28356 | 0.11757 | -0.025679 | 0.0022979 |
| 11 | 0 | 0.011095 | -0.029553 | 0.075186 | -0.11446 | 0.10171 | -0.052908 | 0.015716 | -0.0024491 | 0.00015383 |
| 12 | 19.0468 | -0.099186 | 0.053496 | 0.006043 | -0.025389 | 0.018098 | -0.0076658 | 0.0020169 | -0.00029311 | 1.7673e-05 |
| 13 | 0 | -0.12973 | 0.082016 | -0.057902 | 0.040898 | -0.022677 | 0.0084702 | -0.0019932 | 0.000265 | -1.4961e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.98 | mm | 0.11 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | lens table of Embodiment 2 in text.md |
| f_element6 | focal length of element 6 in air |  | -12.6 | mm | 0.101 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -4 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 7.23 | mm | 0.0578 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -4.74 | mm | 0.0379 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -35.37 | mm | 0.283 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.881 mm and the patent prints 5.98. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal length of the single lens `f_element4` differs from the table by 0.8 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
