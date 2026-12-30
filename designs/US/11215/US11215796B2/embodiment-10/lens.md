# Miniature camera lens, 5 elements, 3.77 mm

- lens: US11215796B2/embodiment-10
- source: US11215796B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly comprising five lenses of +−++− refractive powers". It has 5 elements and 10 aspheric
surfaces. The focal length is 3.77 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.305 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4497 | 0.5629 | 1.5 / 81.6 | element 1, asphere |
| 2 | 9.3699 | 0.2096 | air | asphere |
| 3 | -18.7156 | 0.21 | 1.82 / 24.1 | element 2, asphere |
| 4 | 8.9542 | 0.3181 | air | asphere |
| 5 | -106.0898 | 0.5246 | 1.54 / 56.1 | element 3, asphere |
| 6 | -5.842 | 0.5693 | air | asphere |
| 7 | -500 | 0.6171 | 1.54 / 56.1 | element 4, asphere |
| 8 | -2.876 | 0.6 | air | asphere |
| 9 | 2.7142 | 0.21 | 1.54 / 55.7 | element 5, asphere |
| 10 | 0.8804 | 0.35 | air | asphere |
| 11 | infinity | 0.11 | 1.52 / 64.2 |  |
| 12 | infinity | 0.2184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1395 | 0.012102 | -0.036667 | 0.39315 | -2.0804 | 6.6892 | -13.121 | 15.306 | -9.7435 | 2.5994 |
| 2 | 46.977 | -0.027793 | -0.057954 | 0.69367 | -3.9192 | 13.178 | -27.278 | 33.797 | -22.932 | 6.5363 |
| 3 | -99 | -0.051598 | 0.090695 | 0.1861 | -0.8408 | 1.495 | -1.2807 | 0.44588 | 0 | 0 |
| 4 | 88.9022 | -0.049963 | 0.16293 | -0.22407 | 0.61297 | -1.2593 | 1.3806 | -0.5364 | 0 | 0 |
| 5 | -99 | -0.14258 | 0.061816 | -0.6386 | 3.1967 | -10.21 | 19.723 | -22.568 | 13.937 | -3.4699 |
| 6 | 23.7623 | -0.10283 | -0.031271 | 0.12947 | -0.5476 | 1.3757 | -2.1127 | 1.9417 | -0.98376 | 0.21432 |
| 7 | 99 | -0.057902 | -0.045163 | -0.0060536 | -0.019995 | 0.0795 | -0.11559 | 0.088836 | -0.033284 | 0.0047711 |
| 8 | -0.1689 | -0.0096767 | 0.026784 | -0.1697 | 0.25786 | -0.22869 | 0.12635 | -0.040954 | 0.0070468 | -4.9604E-04 |
| 9 | -99 | -0.63104 | 0.69131 | -0.62813 | 0.42856 | -0.1953 | 0.056985 | -0.010203 | 0.0010203 | -4.3632E-05 |
| 10 | -7.4436 | -0.2218 | 0.19965 | -0.12725 | 0.055922 | -0.016491 | 0.003176 | -3.828E-04 | 2.6205E-05 | -7.7669E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
- The heading of Table 20 reads "A4 A6 A5 A10" in the text; "A5" stands for A8. The file had the
  third column as a term in the fifth power.
- K was one too low on every surface. The printed numbers are the conic constants: with them rays
  meet within 1 micrometre.
