# Miniature camera lens, 7 elements, 7.2 mm

- lens: US11747594B2/embodiment-9
- source: US11747594B2
- example: Embodiment 9, in text.md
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
| 1 | infinity | -0.5477 | air | 0 in the patent, stop |
| 2 | 1.6767 | 0.8347 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -31.8661 | 0.1218 | air | 2 in the patent, asphere |
| 4 | -220.428 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.5556 | 0.4301 | air | 4 in the patent, asphere |
| 6 | -4.4766 | 0.2927 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | -2.5104 | 0.1109 | air | 6 in the patent, asphere |
| 8 | -5.3755 | 0.2037 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 8.722 | 0.456 | air | 8 in the patent, asphere |
| 10 | -11.5625 | 0.22 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -11.6032 | 0.9197 | air | 10 in the patent, asphere |
| 12 | -4.9057 | 0.3534 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -5.135 | 0.9304 | air | 12 in the patent, asphere |
| 14 | -2.1762 | 0.4767 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -5.6027 | 0.34 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.3 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.0522 | 0.0011359 | -0.001435 | 0.0021848 | -0.0021564 |
| 3 | 25 | -0.0035738 | 0.0035121 | -0.001758 | 0.00088933 |
| 4 | -30 | 0.011652 | 0.0069666 | 0.0069492 | 0.00030423 |
| 5 | 8.4899 | 0.013964 | 0.0097227 | 0.0059964 | 0.0080571 |
| 6 | 12.9372 | -0.033967 | 0.023605 | 0.0014355 | -0.01555 |
| 7 | -2.6555 | 0.0080502 | -0.010353 | -0.012342 | -0.009196 |
| 8 | -5.836 | 0.08391 | -0.027834 | 0.0050557 | 0.00024762 |
| 9 | -30 | -0.018414 | 0.0061896 | 0.006017 | 0.0010423 |
| 10 | 25 | -0.088863 | -0.024416 | -0.000899 | -0.0080996 |
| 11 | 25 | -0.020235 | -0.002408 | 0.0003978 | 0.0006193 |
| 12 | -10.1878 | 0.0068593 | -0.000179 | -6.03e-05 | -2.567e-05 |
| 13 | -1.7461 | 0.017051 | -0.007215 | 0.00156 | -0.00012771 |
| 14 | -7.3221 | -0.013578 | 0.0007116 | 0.000295 | -2.7374e-05 |
| 15 | -26.6259 | -0.014207 | -0.001063 | 0.0003341 | -2.6684e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.13 | printed | lens table of Embodiment 9 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | lens table of Embodiment 9 in text.md |
| f_element6 | focal length of element 6 in air |  | -430.87 | mm | 3.45 | printed | lens table of Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.25 | mm | 0.042 | printed | lens table of Embodiment 9 in text.md |
| f_element7 | focal length of element 7 in air |  | -6.97 | mm | 0.0558 | printed | lens table of Embodiment 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 8.46 | mm | 0.0677 | printed | lens table of Embodiment 9 in text.md |
| f_element4 | focal length of element 4 in air |  | -6.06 | mm | 0.0485 | printed | lens table of Embodiment 9 in text.md |
| f_element5 | focal length of element 5 in air |  | 6646.43 | mm | 53.2 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.09 mm and the patent prints 7.20. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding, the same for all
  lenses of this maker in the collection part, every printed focal length follows within about 0.2
  %.
- The focal length of the single lens `f_element5` differs from the table by 1.8 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
