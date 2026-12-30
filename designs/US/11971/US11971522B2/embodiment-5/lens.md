# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11971522B2/embodiment-5
- source: US11971522B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including six lenses of +−++−−, +−+−+−, +−−+−−, +−+++−, or +−++−+ refractive powers". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half field of 18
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
- Half field: 18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | 0 in the patent, stop |
| 2 | 2.1179 | 0.7201 | 1.53 / 56 | 1 in the patent, element 1, asphere |
| 3 | 1483.6488 | 0.1993 | air | 2 in the patent, asphere |
| 4 | 2.7483 | 0.2 | 1.61 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | 1.2463 | 0.129 | air | 4 in the patent, asphere |
| 6 | 2.1001 | 0.8714 | 1.53 / 56 | 5 in the patent, element 3, asphere |
| 7 | 5.3237 | 1.2686 | air | 6 in the patent, asphere |
| 8 | -3.1826 | 0.2202 | 1.53 / 56 | 7 in the patent, element 4, asphere |
| 9 | -2.5219 | 0.1155 | air | 8 in the patent, asphere |
| 10 | 13.6949 | 0.3181 | 1.61 / 26.6 | 9 in the patent, element 5, asphere |
| 11 | 17.4816 | 0.1681 | air | 10 in the patent, asphere |
| 12 | -3.4015 | 0.2 | 1.53 / 56 | 11 in the patent, element 6, asphere |
| 13 | -164.9617 | 0.4659 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.9137 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4705 | -0.0036878 | -0.038728 | 0.12155 | -0.23343 | 0.27286 | -0.19853 | 0.088043 | -0.021886 | 0.0023504 |
| 3 | 99 | -0.0064552 | 0.030095 | -0.076261 | 0.09278 | -0.058713 | 0.014925 | 0.0030873 | -0.0027925 | 0.0005069 |
| 4 | -19.9544 | -0.092423 | 0.22522 | -0.68595 | 1.3504 | -1.7443 | 1.4731 | -0.78226 | 0.23642 | -0.030918 |
| 5 | -3.9414 | -0.057631 | 0.46966 | -1.8621 | 4.5578 | -7.2445 | 7.3973 | -4.6542 | 1.6372 | -0.2458 |
| 6 | -2.263 | -0.029211 | 0.24901 | -1.0541 | 2.7778 | -4.6997 | 5.0244 | -3.2623 | 1.1714 | -0.17818 |
| 7 | -56.2994 | -0.0002866 | -0.020075 | -0.099492 | 0.36315 | -0.67455 | 0.75227 | -0.50158 | 0.18365 | -0.028419 |
| 8 | 6.0675 | 0.20817 | -0.62925 | 0.63644 | 0.26025 | -2.8386 | 5.1579 | -4.6331 | 2.1586 | -0.41587 |
| 9 | -17.7174 | 0.50978 | -1.7433 | 3.872 | -6.3323 | 6.9789 | -4.9828 | 2.2223 | -0.56418 | 0.06217 |
| 10 | -84.7599 | 0.2849 | -1.1013 | 2.2953 | -3.2347 | 2.9114 | -1.6146 | 0.52162 | -0.086996 | 0.0054122 |
| 11 | 88.0388 | -0.13392 | 0.048607 | -0.099244 | 0.26358 | -0.41985 | 0.3899 | -0.20783 | 0.058462 | -0.0066911 |
| 12 | -4.5127 | -0.26562 | 0.45959 | -0.43956 | 0.36315 | -0.25733 | 0.13231 | -0.042949 | 0.0077563 | -0.00059482 |
| 13 | -99 | -0.19603 | 0.29016 | -0.24041 | 0.13254 | -0.060147 | 0.023846 | -0.0068312 | 0.0011358 | -8.1244e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.12 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.97 | mm | 0.0318 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.92 | mm | 0.0314 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 5.94 | mm | 0.0475 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 20.39 | mm | 0.163 | printed | lens table of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | 100 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.51 | mm | 0.0521 | printed | lens table of Embodiment 5 in text.md |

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
