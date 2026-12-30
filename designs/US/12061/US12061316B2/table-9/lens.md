# Wide-angle lens, 6 elements, 2.68 mm, f/2.4025

- lens: US12061316B2/table-9
- source: US12061316B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.4025
- half_field_deg: 63.74
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.68 mm at f/2.4025, with a half
field of 63.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4025 (focal length divided by entrance pupil diameter).
- Half field: 63.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.3138 | 0.3807 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 21.9015 | 0.9067 | air | asphere |
| 3 | 5.4013 | 0.9575 | 1.5459 / 56.11 | element 2, asphere |
| 4 | -1.5768 | 0.02 | air | asphere |
| 5 | 3.4999 | 0.23 | 1.6795 / 19.25 | element 3, asphere |
| 6 | 1.9398 | 0.6 | air | asphere |
| 7 | -17.9929 | 1.0011 | 1.5459 / 56.11 | element 4, asphere |
| 8 | -1.4813 | 0.02 | air | asphere |
| 9 | 23.3757 | 0.3995 | 1.6461 / 23.53 | element 5, asphere |
| 10 | -6.8086 | 0.3214 | air | asphere |
| 11 | -4.6119 | 0.36 | 1.6461 / 23.53 | element 6, asphere |
| 12 | 1.5783 | 0.2332 | air | asphere |
| 13 | infinity | 0.11 | 1.5183 / 64.17 | filter or cover glass |
| 14 | infinity | 0.625 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -8.177 | 1.84E-01 | -9.7E-02 | 3.5E-02 | 1.7E-02 | -3.4E-02 | 2.3E-02 | -8E-03 | 1E-03 | 0 |
| 2 | -99 | 2.47E-01 | 9E-03 | -2.72E-01 | 5.65E-01 | -3.14E-01 | -4.56E-01 | 8.94E-01 | -5.73E-01 | 1.29E-01 |
| 3 | -18.227 | -2.3E-02 | -9.3E-02 | 2.718E+00 | -2.8731E+01 | 1.541E+02 | -4.83E+02 | 8.875E+02 | -8.859E+02 | 3.697E+02 |
| 4 | -1.885 | 1E-03 | -9.5E-02 | -4.67E-01 | 1.886E+00 | -2.784E+00 | 8.87E-01 | 1.888E+00 | -2.038E+00 | 5.98E-01 |
| 5 | 2.507 | -1.78E-01 | 3.08E-01 | -1.01E+00 | 2.298E+00 | -3.163E+00 | 2.464E+00 | -9.82E-01 | 1.35E-01 | 1.1E-02 |
| 6 | -0.856 | -2.49E-01 | 4.85E-01 | -1.091E+00 | 1.904E+00 | -2.247E+00 | 1.696E+00 | -7.81E-01 | 1.99E-01 | -2.2E-02 |
| 7 | 92.137 | -5E-03 | 4.6E-02 | -5.2E-02 | 2.1E-02 | 8E-03 | -1.1E-02 | 5E-03 | -1E-03 | 0 |
| 8 | -0.964 | 3.2E-02 | 1.52E-01 | -3.18E-01 | 3.31E-01 | -2.12E-01 | 8.6E-02 | -2.1E-02 | 3E-03 | 0 |
| 9 | 35.597 | 1.1E-02 | 1.25E-01 | -2.86E-01 | 2.62E-01 | -1.43E-01 | 4.8E-02 | -1E-02 | 1E-03 | 0 |
| 10 | 7.251 | 1.61E-01 | -1.25E-01 | -1.5E-02 | 5.7E-02 | -3.3E-02 | 1E-02 | -2E-03 | 0 | 0 |
| 11 | -8.664 | 7.8E-02 | -2.41E-01 | 1.63E-01 | -4.9E-02 | 6E-03 | 0 | 0 | 0 | 0 |
| 12 | -1.015 | -1.97E-01 | 6.4E-02 | -8E-03 | -2E-03 | 1E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0128 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The text says that the stop is between the first and the second lens. The table prints the
  distance from the stop to the image, SL = 4.9026; the total length minus SL is 1.2874, and that is
  the vertex of surface 3.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
