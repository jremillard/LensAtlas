# Miniature camera lens, 6 elements, 3.939 mm, f/2.4

- lens: US11009681B2/table-7
- source: US11009681B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.939
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Photographing lens".
It has 6 elements and 10 aspheric surfaces. The focal length is 3.939 mm at f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.758.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.385 | 1.898 | 1.59 / 68.6 | element 1 |
| 2 | 4.622 | 2.466 | air |  |
| 3 | 8.388 | 4.301 | 1.65 / 21.5 | element 2, asphere |
| 4 | 2.807 | 0.876 | air | asphere |
| 5 | 9.626 | 1.599 | 1.68 / 31.6 | element 3, asphere |
| 6 | -5.369 | 0.277 | air | asphere |
| 7 | infinity | -0.147 | air |  |
| 8 | 3.575 | 1.709 | 1.54 / 56.1 | element 4, asphere |
| 9 | -3.233 | 0.2 | air | asphere |
| 10 | -3.832 | 1.301 | 1.66 / 20.4 | element 5, asphere |
| 11 | -26.918 | 0.965 | air | asphere |
| 12 | 8.920 | 1.04 | 1.54 / 56.1 | element 6, asphere |
| 13 | 3.288 | 0.991 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.26 | -5.32E-04 | -3.67E-05 | -6.98E-06 | 1.91E-07 | 0 |
| 4 | 0.16 | 8.75E-03 | -7.92E-04 | -6.25E-06 | -1.54E-04 | 0 |
| 5 | 9.64 | 4.46E-03 | -8.82E-04 | -1.89E-04 | -6.74E-05 | 0 |
| 6 | -0.11 | -3.1E-03 | 6.95E-04 | -5.44E-04 | 1.13E-04 | 0 |
| 8 | 1.37 | -1.33E-02 | -1.32E-03 | -5.73E-04 | -3.1E-04 | 0 |
| 9 | 1.03 | -1.88E-02 | 1.01E-02 | -3.66E-03 | 4.55E-04 | 0 |
| 10 | 1.9 | -4.36E-03 | 1.28E-02 | -5.01E-03 | 9E-04 | -2.98E-06 |
| 11 | 99.77 | 8.47E-03 | 7.59E-03 | -1.96E-03 | 3.66E-04 | -2.57E-05 |
| 12 | -103.5 | -3.33E-02 | 8.11E-04 | 1.3E-03 | -3.84E-04 | 3.83E-05 |
| 13 | -7.56 | -2.18E-02 | 2.97E-03 | -3.78E-04 | 2.47E-05 | -7.93E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.939 | mm | 0.0208 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2 the focal length is
  3.958 mm and the rays meet; with the printed ones it is 3.958 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
