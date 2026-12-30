# Miniature camera lens, 7 elements, 7.19 mm

- lens: US11747594B2/embodiment-4
- source: US11747594B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.19
- f_number: not given
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.19 mm, with a half
field of 24.7 degrees.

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
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5492 | air | 0 in the patent, stop |
| 2 | 1.6792 | 0.8137 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 100.4915 | 0.1504 | air | 2 in the patent, asphere |
| 4 | 6.7106 | 0.2383 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.3386 | 0.5764 | air | 4 in the patent, asphere |
| 6 | -5.577 | 0.2897 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | -3.9071 | 0.02 | air | 6 in the patent, asphere |
| 8 | -4.3075 | 0.2 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -5.1792 | 0.02 | air | 8 in the patent, asphere |
| 10 | 9.0717 | 0.2 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 3.7125 | 1.1023 | air | 10 in the patent, asphere |
| 12 | -6.2283 | 0.2916 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -4.06 | 1.0092 | air | 12 in the patent, asphere |
| 14 | -1.6859 | 0.429 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -4.8186 | 0.6095 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.0667 | 0.0014277 | -0.00028 | -0.00025 | 0.00011612 | -7.3217e-05 | -0.0003 |
| 3 | -30 | -0.0016669 | -0.00033 | -9.3e-05 | -3.6174e-05 | -3.68e-05 | -5.4e-05 |
| 4 | -0.2849 | -0.00015874 | 0.001586 | 0.002811 | 0.0029427 | 0.0013642 | -0.00115 |
| 5 | 2.984 | 0.011742 | 0.006268 | 0.007123 | 0.0083191 | 0.0047823 | 0.004962 |
| 6 | 3.6514 | 0.038656 | -0.0041 | 0.001789 | 0.00065749 | 0.0010313 | 0.003222 |
| 7 | -2.2682 | 0.0037601 | 0.001846 | 0.001469 | 0.0012978 | 0.00064312 | -0.00022 |
| 8 | 2.0257 | -0.019202 | 0.021832 | 0.003485 | 0.0016864 | 0.00039375 | -0.00028 |
| 9 | -0.1944 | 0.00013275 | 0.001988 | 0.000772 | 5.5041e-05 | -1.5111e-06 | 0.000421 |
| 10 | -30 | -0.012454 | -0.01427 | -0.0015 | 6.189e-06 | -6.5446e-05 | -0.00029 |
| 11 | 0.7608 | -0.00064962 | 2.37e-05 | -0.00017 | -0.00020167 | -3.0273e-05 | 7.92e-06 |
| 12 | -23.4222 | -0.0012886 | 0.002125 | 0.000168 | 1.9049e-05 | -1.5616e-05 | -1.9e-06 |
| 13 | 1.3454 | 0.023036 | -0.00071 | 0.00079 | -0.00012166 | -4.3878e-06 | -6.2e-08 |
| 14 | -4.8717 | -0.01235 | 0.002232 | 0.00017 | -3.5536e-05 | 3.9347e-07 | 1.75e-08 |
| 15 | -29.9881 | -0.013219 | 0.000603 | -0.00026 | 9.789e-06 | 6.0415e-07 | 4.27e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.19 | mm | 0.13 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | lens table of Embodiment 4 in text.md |
| f_element6 | focal length of element 6 in air |  | 17.35 | mm | 0.139 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.51 | mm | 0.0441 | printed | lens table of Embodiment 4 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.07 | mm | 0.0406 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 19.13 | mm | 0.153 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | -51.01 | mm | 0.408 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -11.66 | mm | 0.0933 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.073 mm and the patent prints 7.19. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
