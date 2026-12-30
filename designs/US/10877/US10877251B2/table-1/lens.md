# Miniature camera lens, 6 elements, 1.027 mm, f/2.03

- lens: US10877251B2/table-1
- source: US10877251B2
- example: Table 1-1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.027
- f_number: 2.03
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.027 mm at f/2.03, with a half field of 88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.230 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.650 | 2.15 | air |  |
| 3 | 1273.127 | 0.7 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.296 | 1.194 | air | asphere |
| 5 | 170.395 | 1.1 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.358 | 0.6 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 3.317 | 1 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.215 | 0.1 | air | asphere |
| 10 | -1.763 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.057 | 0.1 | air | asphere |
| 12 | 2.683 | 1.72 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.390 | 1.039 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.9846E-02 | -1.7346E-02 | 2.6656E-03 | -1.4371E-04 | 0 |
| 4 | -0.35527 | 3.8726E-02 | 4.9947E-02 | -8.4321E-02 | 2.1002E-02 | 0 |
| 5 | 0 | 2.053E-02 | 2.7199E-03 | -2.0777E-02 | 8.3617E-03 | 0 |
| 6 | 0 | 2.3762E-02 | -7.8308E-03 | -3.3423E-03 | 4.1325E-03 | 0 |
| 8 | 0 | 3.7575E-02 | -2.8408E-02 | 8.925E-03 | -7.5764E-03 | 0 |
| 9 | 0 | 1.6221E-01 | -4.9543E-05 | -7.3798E-02 | 7.1507E-02 | 0 |
| 10 | 0 | -7.5154E-02 | 1.0022E-01 | -1.0018E-01 | 6.0407E-02 | 0 |
| 11 | 0 | -1.4508E-01 | 9.0501E-02 | -3.5652E-02 | 6.3188E-03 | 0 |
| 12 | 0 | -2.1899E-02 | 3.2373E-03 | 6.3443E-04 | -1.5993E-04 | 0 |
| 13 | -0.44639 | 6.2472E-02 | 5.0954E-03 | 2.4616E-03 | -1.3455E-03 | 4.5904E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.027 | mm | 0.00411 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 9 is -7.3798E-02, the patent text has 7.3798E-02. Only so do the
  rays of the whole field meet; the other examples of this lens have a minus sign there too.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
