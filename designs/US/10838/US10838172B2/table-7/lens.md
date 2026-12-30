# Miniature camera lens, 5 elements, 5.605 mm, f/2.8

- lens: US10838172B2/table-7
- source: US10838172B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.605
- f_number: 2.8
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly,
device, and image forming method". It has 5 elements and 10 aspheric surfaces. The focal length is
5.605 mm at f/2.8, with a half field of 27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.391 | 0.723 | 1.534 / 55.7 | element 1, asphere |
| 2 | 17.491 | 0.03 | air | asphere |
| 3 | 16.288 | 0.319 | 1.658 / 21.5 | element 2, asphere |
| 4 | 2.979 | 1.003 | air | asphere |
| 5 | 170.801 | 0.328 | 1.547 / 56.1 | element 3, asphere |
| 6 | 6.143 | 0.544 | air | asphere |
| 7 | 17.822 | 1.152 | 1.547 / 56.1 | element 4, asphere |
| 8 | 3.463 | 0.173 | air | asphere |
| 9 | 14.397 | 0.61 | 1.642 / 23.9 | element 5, asphere |
| 10 | -93.616 | 0.03 | air | asphere |
| 11 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 12 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.85E-03 | -1.48E-03 | 1.32E-02 | -1.39E-02 | 9.49E-03 | 0 | 0 |
| 2 | -1380 | 4.9E-02 | -1.76E-02 | 4.28E-02 | -1.04E-02 | 0 | 0 | 0 |
| 3 | 88.8 | 2.17E-02 | 2.67E-02 | 3.09E-03 | 6.65E-04 | 2.66E-03 | 2.39E-03 | 0 |
| 4 | 2.2 | 4.64E-02 | 2.52E-02 | 1.37E-01 | -3E-01 | 3.5E-01 | 0 | 0 |
| 5 | -2.11E+16 | -1.64E-01 | 3.05E-03 | -2.51E-02 | 5.41E-02 | -3.82E-02 | 0 | 0 |
| 6 | -5.57 | -1.55E-01 | 2.43E-02 | 6.13E-03 | 3.15E-03 | -1.62E-03 | 0 | 0 |
| 7 | -881 | -6.28E-02 | -3.05E-02 | 1.69E-02 | -2.64E-03 | 1.76E-04 | -2.24E-05 | 0 |
| 8 | -11.1 | -2.91E-02 | 1.73E-03 | -9.6E-04 | 1.33E-04 | 1.21E-05 | -3.63E-06 | 0 |
| 9 | -894 | -7.71E-02 | 6.23E-02 | -2.85E-02 | 7.54E-03 | -1.15E-03 | 9.52E-05 | -3.39E-06 |
| 10 | -1.29E+26 | -1.31E-01 | 7.62E-02 | -2.35E-02 | 3.93E-03 | -3.25E-04 | 1.02E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.605 | mm | 0.0224 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
