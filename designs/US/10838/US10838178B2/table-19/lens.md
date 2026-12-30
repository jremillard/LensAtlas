# Miniature camera lens, 6 elements, 1.388 mm, f/1.46

- lens: US10838178B2/table-19
- source: US10838178B2
- example: Table 10-1, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.388
- f_number: 1.46
- half_field_deg: 103
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.388 mm at f/1.46, with a half field of 103 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.46 (focal length divided by entrance pupil diameter).
- Half field: 103 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.915 | 1.5 | 1.744 / 44.9 | element 1 |
| 2 | 5.598 | 2.681 | air |  |
| 3 | 5000.000 | 0.71 | 1.544 / 55.5 | element 2, asphere |
| 4 | 2.820 | 2.717 | air | asphere |
| 5 | -4.875 | 2 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.804 | 2.676 | air | asphere |
| 7 | infinity | 0.995 | air | stop |
| 8 | 4.458 | 1.7 | 1.544 / 55.5 | element 4, asphere |
| 9 | -3.525 | 0.413 | air | asphere |
| 10 | -6.606 | 0.64 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.760 | 0.253 | air | asphere |
| 12 | 3.420 | 2.8 | 1.59201 / 67.02 | element 6, asphere |
| 13 | -3.000 | 0.16 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 2.063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.0841E-03 | -1.109E-04 | 1.5683E-06 | 2.317E-08 | 0 |
| 4 | 0 | -9.6472E-05 | 1.4463E-03 | -5.6505E-04 | 1.0393E-04 | -8.6359E-06 |
| 5 | 0 | -4.0725E-03 | 5.2324E-04 | -1.8026E-04 | 1.3374E-05 | 0 |
| 6 | 0 | 5.2658E-04 | 5.1197E-05 | -1.0891E-05 | 1.6486E-06 | 0 |
| 8 | 0 | 3.7412E-03 | -1.316E-04 | 2.1307E-04 | -1.6162E-05 | 0 |
| 9 | 0 | 2.132E-02 | -5.9363E-03 | 1.5932E-03 | -1.6788E-04 | 0 |
| 10 | 0 | -6.5266E-03 | -5.5678E-03 | 1.4265E-03 | -1.8418E-04 | 0 |
| 11 | 0 | -2.4169E-02 | 9.4425E-04 | -5.5436E-05 | -1.5717E-05 | 0 |
| 12 | 0 | -8.086E-03 | -5.6801E-05 | 7.9345E-05 | -5.9582E-06 | 0 |
| 13 | 0 | 6.6753E-03 | 4.7984E-04 | -2.2E-05 | 1.6964E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.388 | mm | 0.00555 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
