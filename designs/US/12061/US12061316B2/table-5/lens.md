# Wide-angle lens, 6 elements, 2.677 mm, f/2.2269

- lens: US12061316B2/table-5
- source: US12061316B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.677
- f_number: 2.2269
- half_field_deg: 64.225
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.677 mm at f/2.2269, with a half
field of 64.225 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.2269 (focal length divided by entrance pupil diameter).
- Half field: 64.225 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.8748 | 0.402 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 3.4575 | 0.6318 | air | asphere |
| 3 | 4.1567 | 1.0197 | 1.5459 / 56.11 | element 2, asphere |
| 4 | -1.5164 | 0.03 | air | asphere |
| 5 | 4.3983 | 0.35 | 1.6795 / 19.25 | element 3, asphere |
| 6 | 2.1659 | 0.4057 | air | asphere |
| 7 | -11.5761 | 0.9608 | 1.5459 / 56.11 | element 4, asphere |
| 8 | -1.6883 | 0.03 | air | asphere |
| 9 | 9.0558 | 0.39 | 1.6461 / 23.53 | element 5, asphere |
| 10 | 11.2342 | 0.4906 | air | asphere |
| 11 | 4.2457 | 0.46 | 1.6461 / 23.53 | element 6, asphere |
| 12 | 1.3065 | 0.2344 | air | asphere |
| 13 | infinity | 0.11 | 1.5183 / 64.17 | filter or cover glass |
| 14 | infinity | 0.626 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 13.631 | 2.15E-01 | -1.71E-01 | 1.53E-01 | -1.17E-01 | 6.7E-02 | -2.7E-02 | 7E-03 | -1E-03 | 0 |
| 2 | 11.04 | 2.13E-01 | 9.91E-01 | -7.012E+00 | 2.7091E+01 | -6.4708E+01 | 9.8087E+01 | -9.1582E+01 | 4.8006E+01 | -1.0877E+01 |
| 3 | -6.002 | -1.51E-01 | 2.603E+00 | -2.4468E+01 | 1.4272E+02 | -5.385E+02 | 1.3075E+03 | -1.9712E+03 | 1.6768E+03 | -6.146E+02 |
| 4 | -1.475 | -1.65E-01 | 1.159E+00 | -5.95E+00 | 1.8813E+01 | -3.9594E+01 | 5.4631E+01 | -4.7411E+01 | 2.3447E+01 | -5.045E+00 |
| 5 | 3.691 | -2.58E-01 | 9.61E-01 | -3.448E+00 | 8.543E+00 | -1.4676E+01 | 1.6951E+01 | -1.2531E+01 | 5.342E+00 | -9.96E-01 |
| 6 | -0.848 | -2.07E-01 | 3.33E-01 | -5.62E-01 | 7.81E-01 | -8.87E-01 | 7.73E-01 | -4.67E-01 | 1.68E-01 | -2.7E-02 |
| 7 | 71.242 | 2.3E-02 | -1.4E-02 | -3.4E-02 | 1.2E-01 | -2.07E-01 | 1.98E-01 | -1.06E-01 | 3E-02 | -3E-03 |
| 8 | -0.739 | 1.26E-01 | -4.78E-01 | 9.84E-01 | -1.266E+00 | 1.031E+00 | -5.33E-01 | 1.68E-01 | -2.9E-02 | 2E-03 |
| 9 | -67.782 | 1.29E-01 | -5.16E-01 | 8.56E-01 | -9.29E-01 | 6.62E-01 | -3.07E-01 | 8.7E-02 | -1.4E-02 | 1E-03 |
| 10 | 14.567 | 6.7E-02 | -2.2E-01 | 2.24E-01 | -1.26E-01 | 4.4E-02 | -1E-02 | 1E-03 | 0 | 0 |
| 11 | -7.904 | -1.96E-01 | -1.7E-02 | 8.3E-02 | -4.4E-02 | 1.2E-02 | -2E-03 | 0 | 0 | 0 |
| 12 | -0.807 | -3.28E-01 | 1.73E-01 | -7.2E-02 | 2.2E-02 | -5E-03 | 1E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.677 | mm | 0.0107 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The text says that the stop is between the first and the second lens. The table prints the
  distance from the stop to the image, SL = 5.1412; the total length minus SL is 1.0338, and that is
  the vertex of surface 3.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
