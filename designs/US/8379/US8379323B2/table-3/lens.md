# Miniature camera lens, 6 elements, 4.43 mm, f/2.6

- lens: US8379323B2/table-3
- source: US8379323B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.43
- f_number: 2.6
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.43 mm at f/2.6, with a
half field of 32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.265 | air | stop |
| 2 | 1.490210 | 0.577 | 1.530 / 55.8 | element 1, asphere |
| 3 | -12.436800 | 0.164 | air | asphere |
| 4 | -7.977300 | 0.264 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.643620 | 0.313 | air | asphere |
| 6 | 5.555600 | 0.385 | 1.583 / 30.2 | element 3, asphere |
| 7 | -8.333300 | 0.264 | air | asphere |
| 8 | -2.393140 | 0.353 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.413490 | 0.256 | air | asphere |
| 10 | -4.496300 | 0.5 | 1.530 / 55.8 | element 5, asphere |
| 11 | -1.700290 | 0.49 | air | asphere |
| 12 | -1.096720 | 0.365 | 1.530 / 55.8 | element 6, asphere |
| 13 | -7.575800 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.476032 | 2.54298E-02 | 1.53804E-02 | -2.48347E-03 | 2.90237E-02 | -2.65496E-02 | -7.30649E-04 | 0 |
| 3 | -1 | 2.52926E-02 | 1.54688E-02 | 1.99049E-02 | -1.22054E-01 | 8.7586E-02 | -3.86728E-02 | 0 |
| 4 | -5.91073 | -4.87798E-02 | 1.86193E-01 | -2.6735E-01 | 1.31544E-01 | -8.52223E-02 | 4.62734E-02 | 0 |
| 5 | -1 | -8.08942E-02 | 2.53211E-01 | -2.06546E-01 | 3.88097E-02 | 4.08564E-02 | 1.13271E-02 | 0 |
| 6 | 2.57359 | -1.60529E-01 | 1.82655E-01 | -1.55708E-01 | 1.58151E-01 | -5.94267E-02 | -5.56091E-03 | 0 |
| 7 | -1 | -1.4627E-01 | 1.83422E-01 | -1.13756E-01 | 8.20728E-02 | -1.28951E-02 | -7.52201E-03 | 0 |
| 8 | -1 | -5.32578E-02 | 1.20477E-01 | -1.15296E-02 | -3.54851E-02 | 5.98271E-03 | 2.41084E-03 | 0 |
| 9 | -2.61686 | 3.58071E-03 | 2.01348E-02 | -5.50689E-03 | 3.77441E-04 | 8.2615E-04 | 0 | 0 |
| 10 | 2.18581 | -2.6547E-02 | -1.23894E-02 | 8.28562E-03 | 1.39913E-03 | 2.67068E-05 | -1.62008E-04 | 0 |
| 11 | -0.589386 | 3.9602E-02 | -1.57285E-02 | 3.14502E-02 | -1.16594E-02 | 1.2062E-03 | 1.94351E-05 | 0 |
| 12 | -1.84217 | 6.51573E-02 | -3.25092E-02 | 8.7574E-03 | -6.48225E-04 | 3.90634E-05 | -1.17214E-05 | -2.85019E-06 |
| 13 | -1 | 3.2786E-02 | -2.03748E-02 | 2.9499E-03 | -6.37162E-06 | -4.25862E-05 | -2.83942E-06 | 9.2894E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
