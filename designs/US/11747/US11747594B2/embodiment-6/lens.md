# Miniature camera lens, 7 elements, 7.2 mm

- lens: US11747594B2/embodiment-6
- source: US11747594B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: not given
- half_field_deg: 25.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.2 mm, with a half field
of 25.3 degrees.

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
- Half field: 25.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5302 | air | 0 in the patent, stop |
| 2 | 1.7433 | 0.7627 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 17.2831 | 0.02 | air | 2 in the patent, asphere |
| 4 | 4.9423 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.5691 | 0.7686 | air | 4 in the patent, asphere |
| 6 | -7.0622 | 0.22 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | -5.2647 | 0.1533 | air | 6 in the patent, asphere |
| 8 | -11.3641 | 0.2037 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 5.9727 | 0.423 | air | 8 in the patent, asphere |
| 10 | 103.5561 | 0.2 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -10.7152 | 0.8867 | air | 10 in the patent, asphere |
| 12 | -5.9163 | 0.4013 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -4.3367 | 0.8453 | air | 12 in the patent, asphere |
| 14 | -2.3631 | 0.2654 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -13.3184 | 0.44 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.0486 | -0.00045323 | -0.00027 | 0.0001843 | -4.4108e-05 | -0.00045353 |
| 3 | -30 | -0.0033914 | -0.000171 | 4.573e-05 | 0.00010275 | 0.00016256 |
| 4 | 0.6472 | 0.00064604 | 0.000996 | 0.0021374 | 0.0016951 | 0.00030695 |
| 5 | 2.7719 | 0.0029648 | 0.0060077 | 0.0025747 | 0.0020294 | 0.0045689 |
| 6 | 25 | -0.024016 | 0.0191 | 0.0034976 | 0.0018173 | 1.8014e-05 |
| 7 | -7.1463 | 0.0063044 | 0.0018941 | -0.0006 | 8.1452e-05 | 0.0011599 |
| 8 | -27.1159 | 0.054439 | -0.021962 | 0.0023662 | 0.0010891 | -0.00035463 |
| 9 | -26.1594 | -0.0039991 | 0.0011343 | 0.0004729 | 0.00030047 | 0.0004598 |
| 10 | -30 | -0.060632 | -0.01006 | -0.002282 | -0.0010476 | -0.00076776 |
| 11 | 25 | -0.0076647 | -0.00173 | -0.000489 | -8.1507e-05 | 1.2968e-06 |
| 12 | -19.1404 | 0.0045008 | -9.66e-05 | -4.8e-05 | -1.1152e-05 | -2.5418e-06 |
| 13 | -7.9956 | 0.012603 | -0.007049 | 0.0014325 | -0.00010586 | -5.7539e-07 |
| 14 | -6.2194 | -0.013941 | 0.0004913 | 0.0004167 | -3.5161e-05 | -2.3548e-07 |
| 15 | 20.784 | -0.017316 | 0.0017296 | -0.000135 | 1.0863e-05 | -6.5496e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.14 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.49 | mm | 0.0279 | printed | lens table of Embodiment 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 23.14 | mm | 0.185 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -8.36 | mm | 0.0669 | printed | lens table of Embodiment 6 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.4 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 30.91 | mm | 0.247 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -7.14 | mm | 0.0571 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | 17.8 | mm | 0.142 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.079 mm and the patent prints 7.20. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
