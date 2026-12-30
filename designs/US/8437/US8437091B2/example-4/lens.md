# Wide-angle lens, 3 elements, 0.48 mm, f/3.3

- lens: US8437091B2/example-4
- source: US8437091B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.48
- f_number: 3.3
- half_field_deg: 70.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide viewing angle optical lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.48 mm at f/3.3, with a
half field of 70.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 3.3 (focal length divided by entrance pupil diameter).
- Half field: 70.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.309200 | 0.28 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.202930 | 0.296 | air | asphere |
| 3 | 0.389600 | 0.409 | 1.634 / 23.8 | element 2, asphere |
| 4 | 1.950550 | 0.041 | air | asphere |
| 5 | infinity | 0.087 | air | stop |
| 6 | -4.753900 | 0.514 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.357840 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.223 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -56.4459 | -1.59819E-01 | -6.12917E-02 | 4.09541E-01 | -2.6573E-01 |
| 2 | -2.06566 | 1.01202E+01 | -4.3787E+01 | 3.54388E+02 | -1.33729E+03 |
| 3 | -3.44716 | 6.40921E+00 | -7.62168E+00 | 2.47696E+02 | -1.73869E+03 |
| 4 | -1 | 4.53199E+00 | 9.17692E+01 | -1.61235E+04 | 4.19083E+05 |
| 6 | 99 | -4.01893E+00 | -6.7838E+01 | 1.86686E+03 | -1.23798E+04 |
| 7 | 0 | 1.12115E-01 | 0 | 2.56988E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.00601 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 0.63 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
