# Miniature camera lens, 5 elements, 3.81 mm, f/1.82

- lens: US11561377B2/table-3
- source: US11561377B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.81
- f_number: 1.82
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/1.82, with a
half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.3521 behind surface 1, as printed in the patent.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3423 | 0.6136 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.0014 | 0.0774 | air | asphere |
| 3 | -22.0000 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 6.2206 | 0.3025 | air | asphere |
| 5 | -8.6918 | 0.3905 | 1.55 / 56.1 | element 3, asphere |
| 6 | -5.9576 | 0.5587 | air | asphere |
| 7 | -25.1797 | 0.4651 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.7761 | 0.5078 | air | asphere |
| 9 | -2.4363 | 0.306 | 1.54 / 55.9 | element 5, asphere |
| 10 | 2.3746 | 0.312 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3864 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.9225E-03 | 9.61E-02 | -6.5147E-01 | 2.9133E+00 | -8.1496E+00 | 1.4283E+01 | -1.5251E+01 | 9.0501E+00 | -2.3073E+00 |
| 2 | 0 | -1.0111E-01 | 2.8899E-02 | 5.736E-01 | -2.972E+00 | 8.511E+00 | -1.4841E+01 | 1.4539E+01 | -6.6946E+00 | 7.9843E-01 |
| 3 | 0 | -1.0687E-01 | 3.5211E-01 | -7.7509E-01 | 4.3468E+00 | -1.8981E+01 | 4.8636E+01 | -7.2094E+01 | 5.7879E+01 | -1.9456E+01 |
| 4 | 0 | -1.0104E-02 | 2.4482E-01 | 1.9775E-01 | -1.6052E+00 | 3.0935E+00 | -7.3927E-01 | -5.2952E+00 | 6.8315E+00 | -1.7226E+00 |
| 5 | 0 | -2.39E-01 | -2.0075E-01 | 2.2185E+00 | -1.8528E+01 | 8.6986E+01 | -2.4821E+02 | 4.2081E+02 | -3.9126E+02 | 1.5407E+02 |
| 6 | 0 | -1.7926E-01 | -4.287E-02 | -2.4032E-01 | 1.6511E+00 | -5.5808E+00 | 1.0609E+01 | -1.1513E+01 | 6.6088E+00 | -1.5145E+00 |
| 7 | 0 | 1.4255E-02 | -7.7922E-02 | 7.3126E-03 | 1.062E-01 | -1.8695E-01 | 1.5727E-01 | -7.3109E-02 | 1.8058E-02 | -1.8381E-03 |
| 8 | -2.1004 | 1.0623E-01 | -1.2868E-01 | 1.123E-01 | -3.9647E-02 | -3.0414E-03 | 6.5632E-03 | -1.9826E-03 | 2.4718E-04 | -1.0545E-05 |
| 9 | 0 | -1.107E-01 | -1.3466E-02 | 1.171E-01 | -8.3871E-02 | 3.1013E-02 | -6.9438E-03 | 9.5519E-04 | -7.4806E-05 | 2.5696E-06 |
| 10 | -1 | -2.4665E-01 | 1.6521E-01 | -8.8878E-02 | 3.5916E-02 | -1.0477E-02 | 2.0875E-03 | -2.6761E-04 | 1.9929E-05 | -6.5536E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0523 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 3.812 mm and the rays meet; with
  the printed ones it is 3.765 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
