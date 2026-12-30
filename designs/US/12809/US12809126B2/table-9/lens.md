# Miniature camera lens, 6 elements, 9.959 mm

- lens: US12809126B2/table-9
- source: US12809126B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.959
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LG INNOTEK CO., LTD. from the patent "Optical system and camera module
comprising same". It has 6 elements and 12 aspheric surfaces. The focal length is 9.959 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.727 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 5.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.874 | 1.302 | 1.5343 / 55.656 | element 1, asphere |
| 2 | 14.836 | 0.05 | air | asphere |
| 3 | 5.355 | 0.34 | 1.6714 / 19.238 | element 2, asphere |
| 4 | 3.216 | 0.772 | air | asphere |
| 5 | 20.517 | 0.556 | 1.567 / 37.565 | element 3, asphere |
| 6 | 29.654 | 0.85 | air | asphere |
| 7 | -3.167 | 0.4 | 1.6714 / 19.238 | element 4, asphere |
| 8 | -10.240 | 0.17 | air | asphere |
| 9 | 5.158 | 0.819 | 1.567 / 37.565 | element 5, asphere |
| 10 | -1.637 | 0.144 | air | asphere |
| 11 | -1.903 | 0.5 | 1.5343 / 55.656 | element 6, asphere |
| 12 | 8.431 | 0.408 | air | asphere |
| 13 | infinity | 0.21 | 1.5231 / 54.490 | filter or cover glass |
| 14 | infinity | 3.979 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 | A12 | A14 | A16 | A18 | A20 | A22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0480038 | -7.85E-05 | -2.73E-04 | 1.605E-04 | -4.95E-05 | -3.28E-05 | 3.02E-05 | -1.05E-05 | 1.71E-06 | -1.11E-07 |
| 2 | 0 | 1.3994E-03 | -8.389E-03 | 6.4487E-03 | -2.812E-03 | 6.98E-04 | -9.09E-05 | 4.66E-06 | 0 | 0 |
| 3 | 0 | -6.251E-03 | -8.233E-03 | 6.9945E-03 | -2.828E-03 | 6.591E-04 | -7.06E-05 | 1.95E-06 | 0 | 0 |
| 4 | -0.715905 | -6.136E-03 | -8.82E-04 | 4.186E-04 | 8.413E-04 | -5.25E-04 | 1.355E-04 | -8.69E-06 | 0 | 0 |
| 5 | 0 | -1.3117E-02 | -3.792E-03 | 8.546E-04 | -1.29E-04 | -4.06E-05 | 4.89E-05 | -4.13E-06 | 0 | 0 |
| 6 | 0 | -8.735E-03 | -5.83E-03 | 4.2627E-03 | -2.68E-03 | 1.0559E-03 | -2.04E-04 | 1.68E-05 | 0 | 0 |
| 7 | 0 | 1.48376E-02 | -8.931E-03 | 1.1909E-03 | 4.9941E-03 | -5.003E-03 | 2.311E-03 | -5.93E-04 | 8.18E-05 | -4.78E-06 |
| 8 | 0 | -6.8349E-02 | 3.71692E-02 | -1.9765E-02 | 9.314E-03 | -3.302E-03 | 7.687E-04 | -1.07E-04 | 7.54E-06 | -1.77E-07 |
| 9 | -3.92451 | -1.00902E-01 | 3.46864E-02 | -8.315E-03 | 1.6309E-03 | -3.05E-04 | -7.38E-07 | 1.59E-05 | -2.96E-06 | 1.73E-07 |
| 10 | -6.643618 | -4.4392E-02 | 3.64558E-02 | -1.6181E-02 | 5.735E-03 | -1.638E-03 | 3.224E-04 | -3.88E-05 | 2.54E-06 | -6.95E-08 |
| 11 | -9.176305 | -6.622E-03 | 2.31065E-02 | -1.4422E-02 | 4.7046E-03 | -9.5E-04 | 1.228E-04 | -9.87E-06 | 4.48E-07 | -8.76E-09 |
| 12 | 0 | -9.551E-03 | -4.653E-03 | 2.2904E-03 | -6.25E-04 | 1.102E-04 | -1.27E-05 | 9.26E-07 | -3.85E-08 | 7.04E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.959 | mm | 0.0398 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- "Img" of the value table is taken as the image height; it fits the printed focal length and total
  length.
