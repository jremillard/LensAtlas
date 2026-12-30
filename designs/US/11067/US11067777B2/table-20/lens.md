# Miniature camera lens, 7 elements, 1.27 mm, f/1.45

- lens: US11067777B2/table-20
- source: US11067777B2
- example: Table 20, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.27
- f_number: 1.45
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.27 mm at f/1.45, with a half field
of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8960 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 0.9447 | 2.1701 | air | asphere |
| 3 | 1.9368 | 0.3209 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.6622 | 0.3992 | air | asphere |
| 5 | -8.3579 | 0.239 | 1.67 / 20.4 | element 3, asphere |
| 6 | -11.3173 | 0.2739 | air | asphere |
| 7 | infinity | -0.2542 | air | stop |
| 8 | 2.2104 | 0.7111 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.7947 | 0.4838 | air | asphere |
| 10 | 3.1953 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 11 | 1.2786 | 0.0438 | air | asphere |
| 12 | 1.8359 | 1.1449 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.4276 | 0.34 | air | asphere |
| 14 | -4.7884 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 3.6453 | 0.8676 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -38.7584 | -1.327E-03 | -8.2445E-06 | -3.1345E-06 | 1.0872E-06 | -3.565E-08 |
| 2 | -0.8552 | 2.2914E-03 | 6.9544E-03 | 3.4973E-03 | -9.0223E-04 | 2.1724E-05 |
| 3 | 0.2623 | -9.5326E-04 | -9.526E-03 | -1.0899E-03 | -1.0381E-02 | 0 |
| 4 | 1.5951 | 1.4004E-02 | -1.8193E-03 | -2.0301E-02 | -7.2507E-03 | 0 |
| 5 | 14.9651 | -9.0888E-03 | -1.2943E-02 | -1.887E-02 | -5.5396E-04 | 0 |
| 6 | -36.068 | 1.1879E-02 | -1.1592E-02 | -1.9823E-03 | -6.0496E-03 | 0 |
| 8 | 0.7685 | -4.4789E-03 | 3.1693E-03 | 0 | 0 | 0 |
| 9 | 1.3811 | -2.5441E-02 | 2.3314E-02 | 1.0383E-02 | -3.4136E-03 | 0 |
| 10 | -55.3539 | -1.283E-01 | 3.0899E-02 | -1.7617E-02 | -9.969E-03 | 0 |
| 11 | -8.2422 | -5.7828E-02 | 5.8244E-02 | -2.3368E-02 | 1.2744E-03 | 0 |
| 12 | -13.2311 | 6.6495E-04 | 1.3721E-02 | -1.3929E-03 | -3.2406E-03 | 0 |
| 13 | -3.677 | -3.2138E-02 | -2.0216E-02 | 1.6856E-03 | 1.677E-03 | 0 |
| 14 | 5.8281 | -5.1028E-02 | -5.8151E-02 | 1.1969E-02 | 4.4432E-03 | 0 |
| 15 | 0 | -1.0022E-01 | 1.2537E-02 | -8.1711E-04 | 4.3304E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.27 | mm | 0.0198 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 75 deg | 2 | mm | 0.04 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7, 1.667 for 1.67 / 20.4
  the focal length is 1.269 mm and the rays meet; with the printed ones it is 1.256 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
