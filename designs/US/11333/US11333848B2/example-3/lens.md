# Miniature camera lens, 4 elements, 3.66 mm, f/2.28

- lens: US11333848B2/example-3
- source: US11333848B2
- example: Example 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.28
- half_field_deg: 38.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.66 mm at f/2.28, with a
half field of 38.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.28 (focal length divided by entrance pupil diameter).
- Half field: 38.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.22 | air | stop |
| 2 | 1.386 | 0.743 | 1.54 / 56 | element 1, asphere |
| 3 | 12.616 | 0.043 | air | asphere |
| 4 | -10.930 | 0.236 | 1.66 / 20.37 | element 2, asphere |
| 5 | 16.228 | 0.454 | air | asphere |
| 6 | -2.448 | 0.877 | 1.54 / 56 | element 3, asphere |
| 7 | -1.485 | 0.643 | air | asphere |
| 8 | 4.086 | 0.355 | 1.54 / 56 | element 4, asphere |
| 9 | 1.172 | 0.343 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.13183 | -6.8784E-03 | 2.0984E-02 | -1.3934E-02 | -8.2697E-02 | 1.2532E-01 | -1.0531E-01 |
| 3 | 69.284 | -5.4701E-02 | -4.7689E-03 | -1.0005E+00 | 2.0412E+00 | -1.5702E+00 | 4.1899E-01 |
| 4 | 3.8301 | 8.6918E-02 | -1.9716E-02 | -6.9246E-01 | 1.3814E+00 | -9.3582E-01 | 2.4629E-01 |
| 5 | 31.749 | 1.676E-01 | 1.1491E-01 | -4.9514E-01 | 1.5185E+00 | -2.1021E+00 | 1.2432E+00 |
| 6 | 5.6798 | -9.1845E-03 | -7.2747E-02 | 1.4884E-01 | -1.9012E-02 | -1.0127E-01 | 8.911E-02 |
| 7 | -0.4824 | -1.4664E-02 | 2.1193E-04 | 2.5759E-02 | -2.8786E-02 | 2.4999E-02 | -6.9408E-03 |
| 8 | -182.87 | -3.4703E-01 | 2.0424E-01 | -6.6356E-02 | 1.3514E-02 | -1.5658E-03 | 7.7596E-05 |
| 9 | -8.6282 | -1.465E-01 | 7.2803E-02 | -2.4788E-02 | 5.2321E-03 | -6.3479E-04 | 3.337E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0701 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 3.67 mm and the rays meet; with the printed ones it is 3.722 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
