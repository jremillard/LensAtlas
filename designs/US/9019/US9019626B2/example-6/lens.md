# Miniature camera lens, 6 elements, 4.03 mm, f/2.18

- lens: US9019626B2/example-6
- source: US9019626B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.18
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.03 mm at f/2.18, with a half field
of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.268 | air | stop |
| 2 | 1.567 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 3 | -65.703 | 0.041 | air | asphere |
| 4 | -8.324 | 0.279 | 1.650 / 21.4 | element 2, asphere |
| 5 | 5.719 | 0.503 | air | asphere |
| 6 | 23.407 | 0.24 | 1.614 / 25.6 | element 3, asphere |
| 7 | 21.266 | 0.321 | air | asphere |
| 8 | -1.401 | 0.62 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.959 | 0.2 | air | asphere |
| 10 | -6.921 | 0.32 | 1.634 / 23.8 | element 5, asphere |
| 11 | 51.026 | 0.051 | air | asphere |
| 12 | 1.556 | 0.589 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.000 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.098 | -4.5211E-02 | 3.5294E-02 | -2.0877E-01 | 2.4029E-01 | -1.6567E-01 | -5.9039E-03 | 0 |
| 3 | -20 | -1.4001E-01 | 9.2592E-02 | 2.203E-01 | -4.7114E-01 | 3.2434E-01 | -8.6034E-02 | 0 |
| 4 | -20 | -1.5715E-01 | 2.3865E-01 | 2.0588E-01 | -6.6882E-01 | 6.5102E-01 | -2.1579E-01 | 0 |
| 5 | -13.768 | -4.6731E-02 | 1.3647E-01 | 2.0905E-01 | -6.7862E-01 | 7.3957E-01 | -2.5157E-01 | 0 |
| 6 | -3.2291 | -1.942E-01 | -3.1034E-01 | 7.8752E-01 | -1.9529E+00 | 2.0842E+00 | -7.0655E-01 | 1.5015E-02 |
| 7 | -20 | -1.6097E-01 | -2.12E-01 | 5.806E-01 | -1.043E+00 | 9.3308E-01 | -3.4125E-01 | 3.984E-02 |
| 8 | -4.93 | -1.5188E-01 | 1.6056E-01 | -7.9702E-02 | 1.8006E-02 | -7.314E-03 | 3.0253E-04 | 0 |
| 9 | -1.3143 | -3.3776E-02 | 1.9571E-01 | -4.0037E-01 | 4.4027E-01 | -2.498E-01 | 6.8178E-02 | -7.0831E-03 |
| 10 | -1.108 | 2.6799E-02 | -5.6097E-02 | 1.9952E-02 | -2.4628E-03 | 9.0069E-05 | -1.536E-08 | 0 |
| 11 | -15.351 | -5.2903E-02 | -4.0519E-02 | 2.7397E-02 | -8.708E-03 | 2.4376E-03 | -4.5172E-04 | 3.3211E-05 |
| 12 | -34.822 | -7.3977E-02 | -3.106E-02 | 3.0432E-02 | -8.335E-03 | 1.0403E-03 | -5.2007E-05 | 1.3029E-07 |
| 13 | -10.071 | -5.5929E-02 | 1.4031E-02 | -1.5263E-03 | -3.0284E-04 | 1.3317E-04 | -1.7384E-05 | 8.0751E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0176 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
