# Miniature camera lens, 6 elements, 5.54 mm, f/1.7

- lens: US11914110B2/embodiment-6
- source: US11914110B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Photographic optical
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.54 mm at f/1.7.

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
- Field: image heights up to 4.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7101 | air | stop |
| 2 | 2.1817 | 0.9764 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.934 | 0.1417 | air | 2 in the patent, asphere |
| 4 | 6.5935 | 0.2622 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.7323 | 0.3904 | air | 4 in the patent, asphere |
| 6 | 17.2329 | 0.5441 | 1.54 / 55.7 | 5 in the patent, element 3, asphere |
| 7 | -124.253 | 0.2136 | air | 6 in the patent, asphere |
| 8 | -16.2726 | 0.6222 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -48.9287 | 0.4672 | air | 8 in the patent, asphere |
| 10 | 108.1168 | 0.9133 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -1.686 | 0.3581 | air | 10 in the patent, asphere |
| 12 | -3.1414 | 0.5402 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 2.2726 | 0.2861 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.8045 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.0024 | -0.0014139 | 0.008784 | -0.01829 | 0.024141 | -0.020119 | 0.010584 | -0.0034257 | 0.00062171 | -4.9195e-05 |
| 3 | -72.7529 | -0.019943 | 0.020585 | -0.016333 | 0.018226 | -0.020826 | 0.015608 | -0.0069331 | 0.0016662 | -0.00016741 |
| 4 | -25.6377 | -0.0604 | 0.056714 | -0.024693 | 0.02033 | -0.032454 | 0.032096 | -0.017141 | 0.0047605 | -0.00054138 |
| 5 | -2.3898 | -0.042915 | 0.056159 | -0.055618 | 0.11429 | -0.17688 | 0.16514 | -0.089432 | 0.026077 | -0.0031345 |
| 6 | -97.2809 | -0.033966 | 0.018224 | -0.048413 | 0.071349 | -0.076087 | 0.052971 | -0.022981 | 0.005477 | -0.00052917 |
| 7 | 99 | -0.058782 | 0.026178 | -0.06467 | 0.092241 | -0.09563 | 0.064647 | -0.026645 | 0.0060816 | -0.00059043 |
| 8 | 97.5351 | -0.072733 | 0.031488 | -0.064123 | 0.095371 | -0.098226 | 0.064659 | -0.025463 | 0.0054964 | -0.00050263 |
| 9 | 99 | -0.059897 | 0.033743 | -0.04324 | 0.041936 | -0.026579 | 0.010873 | -0.0027505 | 0.00038949 | -2.3436e-05 |
| 10 | 99 | -0.029939 | 0.0081716 | -0.010727 | 0.0076811 | -0.0041637 | 0.0016185 | -0.00039947 | 5.4108e-05 | -3.0024e-06 |
| 11 | -5.0425 | -0.036162 | 0.015609 | -0.0075175 | 0.0020716 | -0.00038593 | 0.00010098 | -2.2459e-05 | 2.478e-06 | -1.022e-07 |
| 12 | -3.9996 | -0.046436 | 0.017751 | -0.0082615 | 0.0029473 | -0.00060149 | 7.1757e-05 | -5.0337e-06 | 1.9385e-07 | -3.1795e-09 |
| 13 | -12.4188 | -0.03196 | 0.010861 | -0.0032261 | 0.00069123 | -0.00010411 |  | -6.842e-07 | 2.5284e-08 | -4.0245e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.087 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 5.03 | mm | 0.0402 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -13.39 | mm | 0.107 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 28.23 | mm | 0.226 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -36.84 | mm | 0.295 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | 3.05 | mm | 0.0244 | printed | lens table of Embodiment 6 in text.md |
| f_element6 | focal length of element 6 in air |  | -2.37 | mm | 0.019 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.7101 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
- Focal length: the table gives 5.465 mm and the patent prints 5.54. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
