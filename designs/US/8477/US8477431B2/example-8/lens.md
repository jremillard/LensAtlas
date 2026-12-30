# Miniature camera lens, 6 elements, 3.8 mm, f/2.8

- lens: US8477431B2/example-8
- source: US8477431B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/2.8, with a
half field of 35.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.140130 | 0.325 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.846220 | 0.073 | air | asphere |
| 3 | infinity | 0.176 | air | stop |
| 4 | 3.354200 | 0.51 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.119200 | 0.14 | air | asphere |
| 6 | -5.066000 | 0.25 | 1.583 / 30.2 | element 3, asphere |
| 7 | 8.688700 | 0.49 | air | asphere |
| 8 | -8.174600 | 0.325 | 1.634 / 23.8 | element 4, asphere |
| 9 | 7.692300 | 0.12 | air | asphere |
| 10 | -6.823500 | 0.638 | 1.530 / 55.8 | element 5, asphere |
| 11 | -1.367350 | 0.081 | air | asphere |
| 12 | 2.814290 | 0.886 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.179410 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -17.7284 | 1.53377E-01 | -2.66779E-01 | 1.60277E-01 | -7.66802E-02 | 4.67523E-02 | -6.18927E-02 |
| 2 | -1.10348 | -9.96544E-02 | -6.04644E-02 | -1.20108E-01 | 3.62502E-01 | -5.65162E-01 | 3.36529E-01 |
| 4 | -9.55105 | -5.68883E-02 | -1.43334E-01 | 3.48944E-01 | -1.09438E+00 | 1.42113E+00 | -6.82936E-01 |
| 5 | -0.487805 | -1.06794E-01 | -7.71688E-02 | 1.92865E-01 | -4.8439E-01 | 4.53593E-01 | -1.12916E-01 |
| 6 | 0.219297 | -1.52722E-01 | -6.2379E-02 | 3.13692E-01 | -5.86919E-01 | 3.58629E-01 | 0 |
| 7 | -22.5187 | -1.03072E-01 | -3.66512E-02 | 6.14773E-02 | -1.25085E-01 | 6.69047E-02 | 0 |
| 8 | 50 | -1.38935E-01 | 1.66849E-02 | -1.90029E-01 | 2.91054E-01 | -1.75927E-01 | 4.97893E-02 |
| 9 | -49.9874 | -1.536E-01 | 2.78532E-02 | -1.71154E-03 | 2.27671E-03 | 0 | 0 |
| 10 | 11.4543 | 9.39852E-03 | -3.044E-04 | 5.89515E-03 | -2.02116E-03 | 0 | 0 |
| 11 | -4.77098 | -1.38838E-01 | 1.61832E-01 | -1.3312E-01 | 6.99015E-02 | -1.46546E-02 | 6.49483E-04 |
| 12 | 0.272309 | -1.32517E-01 | -4.03474E-03 | 7.31952E-03 | -3.71759E-04 | 1.17701E-04 | -5.79347E-05 |
| 13 | -3.07676 | -9.62083E-02 | 3.31905E-02 | -8.90297E-03 | 1.50536E-03 | -1.39775E-04 | 5.02372E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
