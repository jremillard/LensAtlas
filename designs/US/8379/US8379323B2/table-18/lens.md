# Miniature camera lens, 6 elements, 3.87 mm, f/2.4

- lens: US8379323B2/table-18
- source: US8379323B2
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.4
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.87 mm at f/2.4, with a
half field of 36.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.979400 | 0.551 | 1.540 / 59.7 | element 1, asphere |
| 2 | -12.623500 | 0.035 | air | asphere |
| 3 | infinity | 0.034 | air | stop |
| 4 | 3.353700 | 0.264 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.779060 | 0.458 | air | asphere |
| 6 | 9.090900 | 0.264 | 1.633 / 23.4 | element 3, asphere |
| 7 | 3.333800 | 0.12 | air | asphere |
| 8 | 88.053200 | 0.807 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.964590 | 0.2 | air | asphere |
| 10 | -4.815000 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.261940 | 0.449 | air | asphere |
| 12 | -0.845890 | 0.365 | 1.544 / 55.9 | element 6, asphere |
| 13 | -8.928600 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.987803 | 1.19189E-02 | 1.32652E-02 | -3.28231E-02 | 4.17952E-02 | -2.96506E-02 | 5.03904E-03 | 0 |
| 2 | -1 | 2.74759E-02 | 3.99014E-02 | -6.07463E-02 | -5.71466E-02 | 1.19766E-01 | -4.98155E-02 | 0 |
| 4 | 0.721756 | -7.49505E-02 | 1.92788E-01 | -2.21093E-01 | 1.32781E-01 | -1.0567E-01 | 8.44218E-02 | 0 |
| 5 | -1 | -1.24508E-01 | 1.77816E-01 | -1.32836E-01 | 1.95704E-02 | 3.10376E-02 | -4.70223E-04 | 0 |
| 6 | -10 | -2.87843E-01 | 1.11349E-01 | -1.99612E-01 | 1.78799E-01 | -2.51915E-02 | 2.48194E-04 | 0 |
| 7 | -1 | -2.92941E-01 | 1.78871E-01 | -1.27065E-01 | 7.59034E-02 | -9.42813E-03 | -4.34962E-03 | 0 |
| 8 | -1 | -1.02983E-01 | 8.26696E-02 | 5.12714E-03 | -2.20525E-02 | 7.00717E-03 | -4.1636E-04 | 0 |
| 9 | -0.388802 | -2.10863E-02 | 1.25304E-03 | 1.79295E-03 | 2.10788E-03 | 1.16353E-03 | 0 | 0 |
| 10 | 2.82999 | -2.31414E-02 | -3.15937E-03 | 2.26706E-03 | 5.10046E-04 | 5.10518E-05 | -2.56722E-05 | 0 |
| 11 | -0.750729 | 8.30318E-02 | -2.96885E-02 | 3.43468E-02 | -1.12163E-02 | 1.20946E-03 | -1.43286E-05 | 0 |
| 12 | -1.93753 | 9.16109E-02 | -3.76254E-02 | 8.23798E-03 | -6.78276E-04 | 4.69908E-05 | -6.43029E-06 | -8.96491E-07 |
| 13 | -1 | 4.92806E-02 | -2.27772E-02 | 2.68908E-03 | 3.71859E-05 | -2.87866E-05 | -2.00094E-06 | 4.41366E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
