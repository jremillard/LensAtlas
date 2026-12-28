# Wide-angle lens, 11 elements, 8.258 mm, f/3.6

- lens: US12443007B2/example-5
- source: US12443007B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.258
- f_number: 3.6
- half_field_deg: 61.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 6 aspheric surfaces. The focal length is 8.258 mm at f/3.6, with a half field of
61.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.31916 | 1 | 1.64 / 60.08 | element 1 |
| 2 | 13.15783 | 2.052 | air |  |
| 3 | 20.75402 | 1.979 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 11.80042 | 3.84 | air | asphere |
| 5 | 22.89017 | 2.604 | 1.51633 / 64.14 | element 3 |
| 6 | 8.09476 | 5.29 | air |  |
| 7 | 36.50812 | 1.853 | 1.92286 / 20.88 | element 4, asphere |
| 8 | -694.34539 | 1.5 | air | asphere |
| 9 | 50.65064 | 4.565 | 1.68893 / 31.07 | element 5 |
| 10 | 14.45227 | 1.437 | 1.72 / 50.23 | element 6 |
| 11 | 588.82703 | 1 | air |  |
| 12 | infinity | 4.177 | air | stop |
| 13 | 40.06327 | 1 | 1.91082 / 35.25 | element 7 |
| 14 | 10.18776 | 2.87 | 1.7495 / 35.33 | element 8 |
| 15 | 63.15611 | 0.12 | air |  |
| 16 | 16.64989 | 5.593 | 1.4971 / 81.56 | element 9, asphere |
| 17 | -12.00913 | 0.099 | air | asphere |
| 18 | 40.1308 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 10.79424 | 5.97 | 1.497 / 81.61 | element 11 |
| 20 | -32.50688 | 11.257 | air |  |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 2.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.1372622E-04 | -2.1987709E-05 | -3.5149683E-06 | 3.2842222E-07 | 1.980437E-09 | -4.213003E-10 | -5.6821937E-11 |
| 4 | 0 | 4.3307992E-04 | -2.614062E-05 | -2.5707968E-06 | -5.9874839E-08 | -9.4112008E-09 | 1.4146572E-09 | 2.5165761E-10 |
| 7 | 0 | -2.3570092E-04 | 0 | 2.2029764E-06 | 0 | 2.7373538E-08 | 0 | -7.1060563E-10 |
| 8 | 0 | -2.2337396E-04 | 0 | 3.7905745E-06 | 0 | -2.8561801E-08 | 0 | -3.1083669E-10 |
| 16 | 0 | -4.0234476E-05 | 0 | 4.457684E-07 | 0 | -4.0795207E-09 | 0 | -1.675506E-11 |
| 17 | 0 | 1.7409058E-04 | 0 | -1.0539836E-08 | 0 | 7.0017939E-09 | 0 | -9.2826642E-11 |

| surface | A11 | A12 |
|---|---|---|
| 3 | 1.2523848E-12 | 3.1670693E-13 |
| 4 | -5.8060325E-12 | -1.2104376E-12 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 16 | 0 | 0 |
| 17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.258 | mm | 0.033 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.534 | mm | 0.0621 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
