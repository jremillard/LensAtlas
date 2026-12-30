# Wide-angle lens, 6 elements, 2.677 mm, f/2.2411

- lens: US12061316B2/table-3
- source: US12061316B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.677
- f_number: 2.2411
- half_field_deg: 64.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.677 mm at f/2.2411, with a half
field of 64.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.2411 (focal length divided by entrance pupil diameter).
- Half field: 64.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.3584 | 0.3632 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 3.4195 | 0.6575 | air | asphere |
| 3 | 4.1502 | 1.0377 | 1.5459 / 56.11 | element 2, asphere |
| 4 | -1.5052 | 0.03 | air | asphere |
| 5 | 4.2325 | 0.35 | 1.6795 / 19.25 | element 3, asphere |
| 6 | 2.1214 | 0.4413 | air | asphere |
| 7 | -12.2048 | 0.9204 | 1.5459 / 56.11 | element 4, asphere |
| 8 | -1.6005 | 0.0423 | air | asphere |
| 9 | 14.5143 | 0.39 | 1.6461 / 23.53 | element 5, asphere |
| 10 | 11.2378 | 0.4819 | air | asphere |
| 11 | 4.1654 | 0.46 | 1.6461 / 23.53 | element 6, asphere |
| 12 | 1.3068 | 0.2308 | air | asphere |
| 13 | infinity | 0.11 | 1.5183 / 64.17 | filter or cover glass |
| 14 | infinity | 0.626 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11.815 | 2.42E-01 | -2.03E-01 | 1.81E-01 | -1.36E-01 | 7.6E-02 | -3.1E-02 | 8E-03 | -1E-03 | 0 |
| 2 | 10.543 | 2.22E-01 | 1.125E+00 | -7.742E+00 | 2.9032E+01 | -6.7347E+01 | 9.9211E+01 | -9.0082E+01 | 4.593E+01 | -1.0122E+01 |
| 3 | -7.801 | -1.34E-01 | 2.268E+00 | -2.1016E+01 | 1.21494E+02 | -4.573E+02 | 1.1126E+03 | -1.6851E+03 | 1.442E+03 | -5.321E+02 |
| 4 | -1.392 | -1.8E-01 | 1.181E+00 | -5.663E+00 | 1.6973E+01 | -3.4192E+01 | 4.5484E+01 | -3.8272E+01 | 1.8441E+01 | -3.886E+00 |
| 5 | 0.011 | -2.75E-01 | 9.96E-01 | -3.235E+00 | 7.171E+00 | -1.0986E+01 | 1.1373E+01 | -7.634E+00 | 3.011E+00 | -5.31E-01 |
| 6 | -0.918 | -2.1E-01 | 3.07E-01 | -3.94E-01 | 3.06E-01 | -9.2E-02 | -4.8E-02 | 4.6E-02 | -9E-03 | -1E-03 |
| 7 | 74.489 | 1.4E-02 | 2E-02 | -1.17E-01 | 2.52E-01 | -3.45E-01 | 2.94E-01 | -1.49E-01 | 4.1E-02 | -5E-03 |
| 8 | -0.917 | 1.78E-01 | -5.08E-01 | 9.13E-01 | -1.101E+00 | 8.68E-01 | -4.42E-01 | 1.39E-01 | -2.4E-02 | 2E-03 |
| 9 | 42.436 | 1.64E-01 | -5.27E-01 | 8.11E-01 | -8.51E-01 | 5.94E-01 | -2.71E-01 | 7.6E-02 | -1.2E-02 | 1E-03 |
| 10 | -4.159 | 6.5E-02 | -1.86E-01 | 1.79E-01 | -9.8E-02 | 3.3E-02 | -7E-03 | 1E-03 | 0 | 0 |
| 11 | -4.973 | -1.98E-01 | -2.5E-02 | 9.5E-02 | -5.1E-02 | 1.5E-02 | -3E-03 | 0 | 0 | 0 |
| 12 | -0.808 | -3.3E-01 | 1.72E-01 | -7.1E-02 | 2.2E-02 | -5E-03 | 1E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.677 | mm | 0.0107 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The text says that the stop is between the first and the second lens. The table prints the
  distance from the stop to the image, SL = 5.8118; the total length minus SL is 0.3632, and that is
  the vertex of surface 2.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
