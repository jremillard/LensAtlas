# Miniature camera lens, 6 elements, 4.18 mm, f/2.18

- lens: US9019626B2/example-5
- source: US9019626B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 2.18
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.18 mm at f/2.18, with a half field
of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.18 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.298 | air | stop |
| 2 | 1.567 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.965 | 0.036 | air | asphere |
| 4 | 6.790 | 0.233 | 1.650 / 21.4 | element 2, asphere |
| 5 | 5.719 | 0.503 | air | asphere |
| 6 | -93.000 | 0.24 | 1.614 / 25.6 | element 3, asphere |
| 7 | -155.000 | 0.311 | air | asphere |
| 8 | -1.366 | 0.62 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.942 | 0.088 | air | asphere |
| 10 | -6.312 | 0.32 | 1.634 / 23.8 | element 5, asphere |
| 11 | 177.000 | 0.051 | air | asphere |
| 12 | 2.064 | 0.589 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.188 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0044 | -3.8986E-02 | 4.1929E-02 | -2.1194E-01 | 2.5837E-01 | -1.6567E-01 | -5.9039E-03 | 0 |
| 3 | -15.655 | -1.4008E-01 | 3.5532E-02 | 2.1361E-01 | -4.5667E-01 | 3.2434E-01 | -8.6034E-02 | 0 |
| 4 | -20 | -1.5715E-01 | 1.808E-01 | 2.0588E-01 | -6.5629E-01 | 6.5102E-01 | -2.1046E-01 | 0 |
| 5 | -6.3765 | -2.3945E-02 | 1.1607E-01 | 2.0905E-01 | -6.7862E-01 | 7.6313E-01 | -2.5157E-01 | 0 |
| 6 | -7.6774 | -1.6281E-01 | -3.1034E-01 | 8.6831E-01 | -1.9825E+00 | 2.0514E+00 | -7.0658E-01 | 1.5015E-02 |
| 7 | -20 | -9.8686E-02 | -2.12E-01 | 5.806E-01 | -1.0297E+00 | 9.3308E-01 | -3.4824E-01 | 3.9843E-02 |
| 8 | -4.93 | -1.5188E-01 | 2.0527E-01 | -7.9702E-02 | 1.8006E-02 | -7.314E-03 | 3.0253E-04 | 0 |
| 9 | -1.3143 | -3.3776E-02 | 1.9571E-01 | -3.7993E-01 | 4.4027E-01 | -2.5228E-01 | 6.8179E-02 | -7.0829E-03 |
| 10 | -1.1064 | 1.6513E-02 | -5.6054E-02 | 1.996E-02 | -2.5251E-03 | 9.0069E-05 | -1.5435E-08 | 0 |
| 11 | -15.351 | -5.2301E-02 | -4.0085E-02 | 2.7397E-02 | -8.6811E-03 | 2.4376E-03 | -4.5388E-04 | 3.3211E-05 |
| 12 | -56.674 | -7.2869E-02 | -3.106E-02 | 3.0432E-02 | -8.3777E-03 | 1.04E-03 | -5.239E-05 | 3.3105E-07 |
| 13 | -10.483 | -5.818E-02 | 1.4031E-02 | -1.6592E-03 | -3.0301E-04 | 1.3317E-04 | -1.7384E-05 | 8.0751E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
