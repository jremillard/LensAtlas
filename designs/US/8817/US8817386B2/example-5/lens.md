# Miniature camera lens, 4 elements, 3.9 mm, f/2.88

- lens: US8817386B2/example-5
- source: US8817386B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.88
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.9 mm at f/2.88, with a half field
of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.88 (focal length divided by entrance pupil diameter).
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.276430 | 0.497 | 1.544 / 55.9 | element 1, asphere |
| 2 | -16.515700 | -0.013 | air | asphere |
| 3 | infinity | 0.044 | air | stop |
| 4 | -17.610000 | 0.284 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.127500 | 0.565 | air | asphere |
| 6 | -1.083340 | 0.459 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.944710 | 0.83 | air | asphere |
| 8 | -25.160400 | 0.371 | 1.535 / 56.3 | element 4, asphere |
| 9 | 2.789290 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 | filter or cover glass |
| 11 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.97513 | 3.20444E-01 | -3.03459E-01 | -6.83764E-02 | 6.38973E-01 | -1.33774E+00 | 6.44353E-01 | -3.9897E-02 |
| 2 | 1 | -1.2873E-01 | 2.71816E-01 | -7.38348E-01 | 1.58585E+00 | -3.31141E+00 | 2.83339E+00 | -3.93323E-03 |
| 4 | 0 | 8.79167E-03 | 3.65977E-01 | -1.14796E-01 | -1.70676E+00 | 5.08156E+00 | -4.36121E+00 | -7.5449E-09 |
| 5 | -9.9447 | 2.06739E-01 | 1.2174E-01 | 2.60298E-01 | -6.33331E-01 | 1.61095E+00 | -8.589E-01 | 1.89697E-08 |
| 6 | -0.767731 | -1.94611E-01 | -1.55047E-01 | -4.05759E-01 | 2.23648E+00 | -1.76246E+00 | 7.12092E-01 | -1.02756E-03 |
| 7 | -0.681939 | -5.12579E-02 | 9.86701E-02 | -4.61014E-01 | 6.62726E-01 | -2.24901E-02 | -8.75307E-02 | -7.14675E-02 |
| 8 | 1 | -1.21926E-01 | 3.8336E-02 | 7.03854E-03 | -6.10138E-03 | 1.23671E-03 | -8.54871E-05 | 0 |
| 9 | -0.375124 | -1.75945E-01 | 7.38064E-02 | -2.66234E-02 | 6.48922E-03 | -8.98422E-04 | 5.25004E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.0156 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
