# Miniature camera lens, 7 elements, 4.07 mm, f/1.32

- lens: US11953655B2/example-2
- source: US11953655B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: 1.32
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.07 mm at f/1.32, with a half field
of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.51 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4747 | 0.7349 | 1.81 / 46.6 | element 1, asphere |
| 2 | -400 | 0.04 | air | asphere |
| 3 | 6.2646 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.8255 | 0.1854 | air | asphere |
| 5 | 4.8538 | 0.4412 | 1.55 / 56.1 | element 3, asphere |
| 6 | 26.4609 | 0.4428 | air | asphere |
| 7 | -14.5323 | 0.4502 | 1.55 / 56.1 | element 4, asphere |
| 8 | 53.579 | 0.0884 | air | asphere |
| 9 | 2.9193 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | 2.7963 | 0.2246 | air | asphere |
| 11 | 5.9712 | 0.6506 | 1.55 / 56.1 | element 6, asphere |
| 12 | -1.7565 | 0.3137 | air | asphere |
| 13 | -3.7519 | 0.3229 | 1.54 / 55.8 | element 7, asphere |
| 14 | 2.1238 | 0.3797 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0705 | -0.0036842 | 0.0057195 | -0.010058 | 0.0084109 | -0.0027979 | -7.0608E-04 | 8.8576E-04 |
| 2 | -100 | 0.14386 | -0.29858 | 0.49152 | -0.57788 | 0.46413 | -0.24699 | 0.082799 |
| 3 | 7.6728 | 0.14913 | -0.39826 | 0.68042 | -0.81614 | 0.65586 | -0.3471 | 0.11599 |
| 4 | 0.062 | -0.02778 | -0.039463 | 0.086884 | -0.095429 | 0.029712 | 0.037668 | -0.048154 |
| 5 | 5.6682 | 0.014072 | -0.030075 | 0.15924 | -0.3089 | 0.39319 | -0.30668 | 0.14144 |
| 6 | -4.9891 | -0.0010286 | -0.025204 | 0.14936 | -0.38853 | 0.68001 | -0.7363 | 0.48239 |
| 7 | -1.4324 | -0.023639 | -0.11676 | 0.27562 | -0.60956 | 0.91299 | -0.90525 | 0.56383 |
| 8 | -100 | -0.10998 | -0.10719 | 0.51554 | -1.0563 | 1.1591 | -0.75526 | 0.29792 |
| 9 | -64.9719 | 0.082029 | -0.87173 | 2.3182 | -3.3841 | 2.9386 | -1.5613 | 0.49999 |
| 10 | -43.6037 | 0.046435 | -0.47272 | 0.8991 | -0.93241 | 0.57642 | -0.21677 | 0.04864 |
| 11 | -100 | 0.093546 | -0.17833 | 0.098615 | 0.011694 | -0.048847 | 0.028592 | -0.0081851 |
| 12 | -5.74 | 0.089335 | -0.054855 | -0.070992 | 0.11272 | -0.067989 | 0.022161 | -0.0040972 |
| 13 | -27.4669 | -0.067194 | -0.099279 | 0.093971 | -0.034321 | 0.006938 | -8.3626E-04 | 5.907E-05 |
| 14 | -0.562 | -0.19585 | 0.081356 | -0.027681 | 0.0071258 | -0.0013366 | 1.6489E-04 | -1.1878E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.6528E-04 | 2.6913E-05 |
| 2 | -0.015754 | 0.0012898 |
| 3 | -0.022095 | 0.0018192 |
| 4 | 0.021153 | -0.0033028 |
| 5 | -0.035739 | 0.0039191 |
| 6 | -0.17234 | 0.025832 |
| 7 | -0.19804 | 0.029657 |
| 8 | -0.066744 | 0.0065723 |
| 9 | -0.088928 | 0.006761 |
| 10 | -0.0059987 | 3.1358E-04 |
| 11 | 0.0012154 | -7.497E-05 |
| 12 | 4.0454E-04 | -1.6594E-05 |
| 13 | -2.1983E-06 | 3.1299E-08 |
| 14 | 4.2096E-07 | -4.7872E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | lens table of Example 2 in text.md |
| f_element7 | focal length of element 7 in air |  | -2.48 | mm | 0.0198 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.94 | mm | 0.0315 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 10.8 | mm | 0.0864 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -20.87 | mm | 0.167 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -533.53 | mm | 4.27 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.56 | mm | 0.0205 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.05055). The
  patent means something else, or the number was misread.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
