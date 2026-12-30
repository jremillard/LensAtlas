# Wide-angle lens, 6 elements, 2.677 mm, f/2.2

- lens: US12061316B2/table-1
- source: US12061316B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.677
- f_number: 2.2
- half_field_deg: 64.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.677 mm at f/2.2, with a half field
of 64.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 64.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.8875 | 0.4058 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 3.6126 | 0.6457 | air | asphere |
| 3 | 3.7477 | 1.0307 | 1.5459 / 56.11 | element 2, asphere |
| 4 | -1.5308 | 0.03 | air | asphere |
| 5 | 3.0558 | 0.23 | 1.6795 / 19.25 | element 3, asphere |
| 6 | 1.7680 | 0.4652 | air | asphere |
| 7 | -11.5612 | 0.9728 | 1.5459 / 56.11 | element 4, asphere |
| 8 | -1.6555 | 0.03 | air | asphere |
| 9 | 9.6839 | 0.39 | 1.6461 / 23.53 | element 5, asphere |
| 10 | 9.3906 | 0.5173 | air | asphere |
| 11 | 4.6765 | 0.46 | 1.6461 / 23.53 | element 6, asphere |
| 12 | 1.3598 | 0.2275 | air | asphere |
| 13 | infinity | 0.11 | 1.5183 / 64.17 | filter or cover glass |
| 14 | infinity | 0.626 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.043 | 2.15E-01 | -1.74E-01 | 1.52E-01 | -1.13E-01 | 6.2E-02 | -2.4E-02 | 6E-03 | -1E-03 | 0 |
| 2 | 11.76 | 1.91E-01 | 1.144E+00 | -7.589E+00 | 2.7924E+01 | -6.3726E+01 | 9.2239E+01 | -8.2149E+01 | 4.0989E+01 | -8.804E+00 |
| 3 | -3.104 | -1.27E-01 | 2.187E+00 | -1.9857E+01 | 1.12497E+02 | -4.14E+02 | 9.829E+02 | -1.451E+03 | 1.2093E+03 | -4.344E+02 |
| 4 | -1.784 | -1.3E-01 | 1.088E+00 | -5.678E+00 | 1.7437E+01 | -3.5316E+01 | 4.695E+01 | -3.9413E+01 | 1.8937E+01 | -3.976E+00 |
| 5 | -3.664 | -3.49E-01 | 1.336E+00 | -4.511E+00 | 1.0579E+01 | -1.7293E+01 | 1.9155E+01 | -1.3702E+01 | 5.702E+00 | -1.046E+00 |
| 6 | -1.634 | -3.35E-01 | 7.3E-01 | -1.408E+00 | 1.988E+00 | -2.016E+00 | 1.444E+00 | -7.09E-01 | 2.19E-01 | -3.2E-02 |
| 7 | 70.689 | 1E-03 | 8.3E-02 | -2.99E-01 | 5.84E-01 | -7.33E-01 | 5.84E-01 | -2.83E-01 | 7.6E-02 | -9E-03 |
| 8 | -0.586 | 1.19E-01 | -3.76E-01 | 7.5E-01 | -9.6E-01 | 7.8E-01 | -4.02E-01 | 1.26E-01 | -2.2E-02 | 2E-03 |
| 9 | -74.916 | 1.28E-01 | -4.51E-01 | 7.04E-01 | -7.48E-01 | 5.3E-01 | -2.46E-01 | 7E-02 | -1.1E-02 | 1E-03 |
| 10 | 12.571 | 8.1E-02 | -2.37E-01 | 2.27E-01 | -1.25E-01 | 4.3E-02 | -1E-02 | 1E-03 | 0 | 0 |
| 11 | -27.074 | -1.41E-01 | -6.2E-02 | 9.3E-02 | -4E-02 | 9E-03 | -1E-03 | 0 | 0 | 0 |
| 12 | -0.821 | -2.96E-01 | 1.39E-01 | -5.1E-02 | 1.4E-02 | -3E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.677 | mm | 0.0107 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The text says that the stop is between the first and the second lens. The table prints the
  distance from the stop to the image, SL = 5.1245; the total length minus SL is 1.0515, and that is
  the vertex of surface 3.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
