# Miniature camera lens, 7 elements, 1.24 mm

- lens: US11092787B2/table-3
- source: US11092787B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus having the same". It has 7 elements and 10 aspheric surfaces. The focal length
is 1.24 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.99800 | 0.7 | 1.729160 / 54.6735 | element 1 |
| 2 | 2.70000 | 1.056 | air |  |
| 3 | 1.73954 | 0.4 | 1.544100 / 56.0928 | element 2, asphere |
| 4 | 0.86475 | 1.694 | air | asphere |
| 5 | 3.25400 | 1.15 | 1.834805 / 42.7218 | element 3 |
| 6 | -11.68800 | 0.707 | air |  |
| 7 | 2.56014 | 0.924 | 1.544100 / 56.0928 | element 4, asphere |
| 8 | -1.31817 | 0.061 | air | asphere |
| 9 | -1.16987 | 0.4 | 1.651000 / 21.4851 | element 5, asphere |
| 10 | -178.69605 | 0.042 | air | asphere |
| 11 | 1.68516 | 0.571 | 1.544100 / 56.0928 | element 6, asphere |
| 12 | 2.69636 | 0.158 | air | asphere |
| 13 | 1.58078 | 0.564 | 1.544100 / 56.0928 | element 7, asphere |
| 14 | 2.11300 | 0.5 | air | asphere |
| 15 | infinity | 0.11 | 1.516798 / 64.1983 | filter or cover glass |
| 16 | infinity | 0.346961 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.12985 | -4.87138E-02 | 1.13319E-03 | 4.52245E-04 | -2.85419E-05 |
| 4 | -1.923734 | -4.60091E-02 | -1.5126E-02 | 2.5106E-03 | 3.7655E-04 |
| 7 | -2.331911 | -3.62233E-02 | -1.1711E-01 | 2.53705E-01 | -5.98218E-01 |
| 8 | -0.297674 | 2.78226E-02 | 3.57437E-02 | -1.78962E-01 | 1.31552E-01 |
| 9 | -3.819068 | 6.61356E-02 | -1.97971E-02 | -3.18434E-01 | 2.83804E-01 |
| 10 | 98 | 6.93533E-02 | 4.22977E-02 | -6.51776E-02 | 2.77398E-02 |
| 11 | -6.98309 | 1.02144E-02 | -1.8351E-03 | -2.82294E-03 | -1.99358E-03 |
| 12 | -9.16223 | 5.87977E-03 | -3.44574E-03 | -2.21578E-03 | -1.23698E-03 |
| 13 | -7.295668 | -7.55875E-02 | -3.65516E-03 | 5.37093E-04 | 2.46945E-04 |
| 14 | -4.5498 | -7.25461E-02 | 7.50126E-03 | -2.87088E-03 | 5.45493E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.00522 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  8, 9, 10, 11, 12, 13, 14, 15, 16, 17.
