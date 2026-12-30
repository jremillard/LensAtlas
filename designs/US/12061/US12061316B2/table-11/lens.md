# Wide-angle lens, 6 elements, 2.69 mm, f/2.4393

- lens: US12061316B2/table-11
- source: US12061316B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 2.4393
- half_field_deg: 61.695
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.69 mm at f/2.4393, with a half
field of 61.695 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4393 (focal length divided by entrance pupil diameter).
- Half field: 61.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.6645 | 0.3625 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 14.5459 | 0.9343 | air | asphere |
| 3 | 4.3848 | 0.882 | 1.5459 / 56.11 | element 2, asphere |
| 4 | -1.6066 | 0.0307 | air | asphere |
| 5 | 4.3362 | 0.2351 | 1.6795 / 19.25 | element 3, asphere |
| 6 | 2.1666 | 0.6 | air | asphere |
| 7 | -10.7495 | 1.0885 | 1.5459 / 56.11 | element 4, asphere |
| 8 | -1.1315 | 0.0558 | air | asphere |
| 9 | -21.4222 | 0.35 | 1.6461 / 23.53 | element 5, asphere |
| 10 | 40.1732 | 0.2254 | air | asphere |
| 11 | 12.5173 | 0.35 | 1.5712 / 37.36 | element 6, asphere |
| 12 | 1.1334 | 0.3005 | air | asphere |
| 13 | infinity | 0.11 | 1.5183 / 64.17 | filter or cover glass |
| 14 | infinity | 0.625 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.817 | 1.97E-01 | -1.22E-01 | 7.2E-02 | -2E-02 | -9E-03 | 1.2E-02 | -5E-03 | 1E-03 | 0 |
| 2 | -99 | 2.75E-01 | -1.29E-01 | 3.03E-01 | -9.96E-01 | 2.474E+00 | -3.627E+00 | 3.094E+00 | -1.412E+00 | 2.62E-01 |
| 3 | -13.513 | -7E-03 | 6.3E-02 | -9.05E-01 | 3.915E+00 | -1.114E+01 | 2.2579E+01 | -4.2015E+01 | 6.2423E+01 | -4.3822E+01 |
| 4 | -1.546 | -4.3E-02 | 3.33E-01 | -2.652E+00 | 9.223E+00 | -1.9937E+01 | 2.7635E+01 | -2.4138E+01 | 1.2124E+01 | -2.691E+00 |
| 5 | 1.843 | -2.01E-01 | 6.44E-01 | -2.584E+00 | 6.676E+00 | -1.1394E+01 | 1.272E+01 | -8.924E+00 | 3.567E+00 | -6.19E-01 |
| 6 | -0.834 | -2.34E-01 | 5.08E-01 | -1.175E+00 | 1.999E+00 | -2.39E+00 | 1.948E+00 | -1.025E+00 | 3.14E-01 | -4.2E-02 |
| 7 | 54.243 | -3.8E-02 | 5.7E-02 | -7E-03 | -6.7E-02 | 1.06E-01 | -8E-02 | 3.4E-02 | -7E-03 | 1E-03 |
| 8 | -1.043 | 7E-02 | 1.16E-01 | -2.58E-01 | 2.29E-01 | -1.09E-01 | 2.9E-02 | -4E-03 | 0 | 0 |
| 9 | 62.653 | 7E-03 | 2.21E-01 | -4.48E-01 | 3.98E-01 | -2.18E-01 | 7.9E-02 | -1.8E-02 | 2E-03 | 0 |
| 10 | 85.631 | 2.6E-01 | -2.64E-01 | 1.07E-01 | -1E-02 | -8E-03 | 4E-03 | -1E-03 | 0 | 0 |
| 11 | -75.714 | 1.99E-01 | -4.87E-01 | 4.22E-01 | -1.97E-01 | 5.6E-02 | -1E-02 | 1E-03 | 0 | 0 |
| 12 | -1.059 | -2.68E-01 | 7.8E-02 | -3E-03 | -6E-03 | 2E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0135 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The text says that the stop is between the first and the second lens. The table prints the
  distance from the stop to the image, SL = 4.878; the total length minus SL is 1.297, and that is
  the vertex of surface 3.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
