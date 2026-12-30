# Miniature camera lens, 6 elements, 4.542 mm

- lens: US9606323B2/table-5
- source: US9606323B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.542
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens group
and electronic apparatus including the same". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.542 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0125 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.725 | 0.638 | 1.535 | element 1, asphere |
| 2 | -28.049 | 0.025 | air | asphere |
| 3 | 3.657 | 0.26 | 1.635 | element 2, asphere |
| 4 | 1.646 | 0.282 | air | asphere |
| 5 | 11.587 | 0.483 | 1.535 | element 3, asphere |
| 6 | 20.7667 | 0.289 | air | asphere |
| 7 | 7.532 | 0.369 | 1.535 | element 4, asphere |
| 8 | 23.697 | 0.457 | air | asphere |
| 9 | -1.75 | 0.397 | 1.635 | element 5, asphere |
| 10 | -2.37 | 0.025 | air | asphere |
| 11 | 1.66 | 0.875 | 1.535 | element 6, asphere |
| 12 | 1.463 | 0.331 | air | asphere |
| 13 | infinity | 0.3 | 1.517 |  |
| 14 | infinity | 0.669 | air |  |
| 15 | infinity | -0.002614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.018889 | 4.59E-04 | -4.79E-04 | -9.31E-03 | 1.0572E-02 | -3.179E-03 |
| 2 | -99.99 | 2.9194E-02 | -1.7686E-02 | 3.616E-03 | -1.564E-03 | -3.267E-03 |
| 3 | -15.90826 | -2.008E-02 | 4.4727E-02 | -3.728E-02 | 6.593E-03 | 8.092E-03 |
| 4 | -5.052966 | 5.3238E-02 | 7.489E-03 | 2.0637E-02 | -7.657E-03 | 1.185E-03 |
| 5 | 0 | -7.62E-03 | -5.881E-03 | 1.2904E-02 | 4.372E-03 | 9.936E-03 |
| 6 | 0 | -4.351E-02 | -7.57E-03 | 4.829E-03 | 7.41E-04 | -8.274E-03 |
| 7 | -21.12385 | -7.273E-02 | -2.7775E-02 | -3.99E-03 | -7.7E-04 | 6.8E-05 |
| 8 | 0 | -1.169E-02 | -6.7131E-02 | 4.4502E-02 | -3.0672E-02 | 1.5898E-02 |
| 9 | -18.42242 | 6.2255E-02 | -6.5276E-02 | 9.882E-03 | -5.958E-03 | 4.99E-03 |
| 10 | 0.187003 | 1.36916E-01 | -7.4376E-02 | 1.4403E-02 | 4.19E-04 | -3.8E-04 |
| 11 | -12.59143 | -6.076E-02 | 4.494E-03 | 1.467E-03 | -2E-04 | -3E-06 |
| 12 | -6.346325 | -4.062E-02 | 8.24E-03 | -1.75E-03 | 2.44E-04 | -2.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.542 | mm | 0.0182 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
