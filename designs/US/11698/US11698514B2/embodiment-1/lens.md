# Miniature camera lens, 6 elements, 6.02 mm, f/2.28

- lens: US11698514B2/embodiment-1
- source: US11698514B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- f_number: 2.28
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.02 mm at f/2.28, with a half field
of 23.3 degrees.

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
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6412 | air | 0 in the patent, stop |
| 2 | 1.5469 | 1.1049 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -10.9451 | 0.1066 | air | 2 in the patent, asphere |
| 4 | -8.0874 | 0.2432 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.903 | 0.5928 | air | 4 in the patent, asphere |
| 6 | -6.0147 | 0.3201 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -2.4694 | 0.0757 | air | 6 in the patent, asphere |
| 8 | -5.0506 | 0.2477 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 4.661 | 0.4288 | air | 8 in the patent, asphere |
| 10 | 114.2101 | 0.3 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 24.078 | 0.6 | air | 10 in the patent, asphere |
| 12 | -9.6056 | 0.4947 | 1.64 / 23.5 | 11 in the patent, element 6, asphere |
| 13 | 11.9275 | 0.1668 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6487 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3106 | 0.015439 | -0.04658 | 0.16537 | -0.31232 | 0.35882 | -0.25176 | 0.10482 | -0.023462 | 0.0020963 |
| 3 | 24.5266 | -0.018791 | 0.24666 | -0.87032 | 1.9542 | -2.8276 | 2.5942 | -1.4553 | 0.45454 | -0.060394 |
| 4 | -36.7076 | -0.088572 | 0.37096 | -0.97792 | 1.8506 | -2.4178 | 2.0979 | -1.1477 | 0.3578 | -0.048254 |
| 5 | -61.2488 | 0.048846 | -0.075035 | 0.43052 | -1.5931 | 3.3468 | -4.236 | 3.1926 | -1.3246 | 0.23317 |
| 6 | -27.0097 | -0.091969 | -0.20701 | 2.0275 | -9.9259 | 28.507 | -52.3 | 58.531 | -36.172 | 9.4221 |
| 7 | -54.507 | -0.52637 | 2.1206 | -5.8655 | 12.788 | -22.593 | 28.945 | -24.55 | 12.319 | -2.767 |
| 8 | -32.4684 | -0.4332 | 1.6902 | -4.3713 | 8.9575 | -15.817 | 21.172 | -18.92 | 9.9382 | -2.3256 |
| 9 | -25.6239 | -0.23021 | 0.58546 | -0.9962 | 1.0368 | -0.332 | -0.64385 | 0.97874 | -0.56227 | 0.12171 |
| 10 | 0 | 0.0056197 | -0.029513 | 0.07824 | -0.1226 | 0.1216 | -0.0766 | 0.029746 | -0.0065137 | 0.00061824 |
| 11 | 0 | -0.0023724 | 0.0045886 | -0.011967 | 0.023638 | -0.028453 | 0.020039 | -0.0081271 | 0.0017536 | -0.00015537 |
| 12 | 17.3088 | -0.10798 | 0.03955 | 0.0092166 | -0.012054 | -0.00097333 | 0.0044466 | -0.001891 | 0.00033036 | -2.1511e-05 |
| 13 | 0.0028 | -0.14826 | 0.12615 | -0.13114 | 0.10865 | -0.061376 | 0.022262 | -0.004965 | 0.00062012 | -3.3122e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.13 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.56 | mm | 0.0205 | printed | lens table of Embodiment 1 in text.md |
| f_element6 | focal length of element 6 in air |  | -8.18 | mm | 0.0654 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.92 | mm | 0.0314 | printed | lens table of Embodiment 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.07 | mm | 0.0486 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -4.4 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -55.96 | mm | 0.448 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.905 mm and the patent prints 6.02. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
