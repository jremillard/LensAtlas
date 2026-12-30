# Miniature camera lens, 7 elements, 7.19 mm

- lens: US11747594B2/embodiment-1
- source: US11747594B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.19
- f_number: not given
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.19 mm, with a half
field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6224 | air | 0 in the patent, stop |
| 2 | 1.7003 | 1.135 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -14.8737 | 0.0901 | air | 2 in the patent, asphere |
| 4 | -9.4367 | 0.26 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 6.359 | 0.3231 | air | 4 in the patent, asphere |
| 6 | 14.9761 | 0.2461 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | -39.1618 | 0.0651 | air | 6 in the patent, asphere |
| 8 | -5.3654 | 0.3037 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 13.9488 | 0.4326 | air | 8 in the patent, asphere |
| 10 | -6.7999 | 0.32 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -12.2705 | 1.0688 | air | 10 in the patent, asphere |
| 12 | -4.4687 | 0.58 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -3.7088 | 0.0664 | air | 12 in the patent, asphere |
| 14 | -3.0865 | 0.389 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -22.0882 | 0.34 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4688 | 0.009637 | -0.00219 | 0.005254 | -0.0023952 |  |  |  |  |
| 3 | -30 | -0.0125 | 0.019682 | -0.01631 | 0.0059373 |  |  |  |  |
| 4 | 16.7337 | 0.019108 | 0.006832 | 0.013534 | -0.067484 | 0.1391 | -0.13265 | 0.062855 | -0.011681 |
| 5 | -1.9547 | 0.035701 | -0.0243 | 0.031741 | -0.19076 | 0.51607 | -0.65821 | 0.40993 | -0.10298 |
| 6 | 25 | -0.04859 | 0.095652 | -0.54152 | 0.63611 | -0.33743 | 0.065424 |  |  |
| 7 | 25 | -0.08541 | 0.56207 | -0.64177 | -0.39893 | 0.92531 | -0.39151 |  |  |
| 8 | 19.7923 | -0.01072 | 0.72777 | -0.59408 | -0.58071 | 1.0834 | -0.46878 |  |  |
| 9 | 25 | 0.028329 | 0.21236 | -0.4708 | 0.65482 | -0.38546 | 0.064582 |  |  |
| 10 | 24.9993 | -0.061 | -0.01237 | -0.05039 | -0.050609 | 0.06099 | -0.0117 |  |  |
| 11 | -3.5435 | -0.01347 | -0.00692 | 0.022769 | -0.12962 | 0.17755 | -0.11798 | 0.040754 | -0.0060466 |
| 12 | 2.8539 | 2.14e-05 | -0.02999 | 0.051822 | -0.031066 | 0.009817 | -0.00179 | 0.00017877 | -7.5087e-06 |
| 13 | 1.384 | 0.097633 | -0.17641 | 0.12849 | -0.048242 | 0.010252 | -0.00122 | 7.1922e-05 | -1.3128e-06 |
| 14 | -11.9843 | 0.050985 | -0.1204 | 0.090341 | -0.037257 | 0.009213 | -0.00135 | 0.00010702 | -3.5644e-06 |
| 15 | 0.9992 | -0.07108 | 0.068259 | -0.04028 | 0.013878 | -0.00296 | 0.000388 | -2.8532e-05 | 8.9474e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.19 | mm | 0.13 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | lens table of Embodiment 1 in text.md |
| f_element6 | focal length of element 6 in air |  | 26.31 | mm | 0.21 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.67 | mm | 0.0454 | printed | lens table of Embodiment 1 in text.md |
| f_element7 | focal length of element 7 in air |  | -6.73 | mm | 0.0538 | printed | lens table of Embodiment 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 16.99 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -7.06 | mm | 0.0565 | printed | lens table of Embodiment 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -28.53 | mm | 0.228 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.077 mm and the patent prints 7.19. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
