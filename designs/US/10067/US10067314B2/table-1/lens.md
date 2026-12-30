# Wide-angle lens, 10 elements, 4.284 mm, f/3.6

- lens: US10067314B2/table-1
- source: US10067314B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.284
- f_number: 3.6
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens
system and camera system including the lens system". It has 10 elements and 4 freeform surfaces. The
focal length is 4.284 mm at f/3.6, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Freeform surface: z = c r² / (1 + sqrt(1 - c² r²)) + the sum of the coefficients times x^m y^n,
  with r² = x² + y² and x, y in mm. x runs along the long side of the image.

## System

- Object at infinity.
- Stop: surface 7.
- F-number 3.6 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.907 | 2.3 | 1.85000 / 24.0 | element 1 |
| 2 | 15.576 | 6.154 | air |  |
| 3 | 52.060 | 1.1 | 1.72500 / 54.0 | element 2 |
| 4 | 10.914 | 6.972 | air |  |
| 5 | -34.072 | 12 | 1.84191 / 25.4 | element 3, freeform |
| 6 | -22.949 | 11.655 | air |  |
| 7 | infinity | 0.542 | air | stop |
| 8 | 21.580 | 4.749 | 1.82541 / 38.7 | element 4 |
| 9 | -20.934 | 3.242 | air |  |
| 10 | -9.636 | 0.8 | 1.84701 / 24.1 | element 5 |
| 11 | 14.033 | 4.969 | 1.68585 / 56.7 | element 6 |
| 12 | -14.694 | 0.15 | air |  |
| 13 | -961.724 | 2.677 | 1.66157 / 58.8 | element 7 |
| 14 | -21.012 | 0.15 | air |  |
| 15 | 22.674 | 0.8 | 1.85000 / 24.0 | element 8 |
| 16 | 16.000 | 2.72 | air |  |
| 17 | 14.609 | 6.85 | 1.64559 / 60.3 | element 9, freeform |
| 18 | -17.340 | 1.098 | air | freeform |
| 19 | -13.863 | 0.8 | 1.85000 / 24.0 | element 10 |
| 20 | -13.129 | 1.431 | air | freeform |
| 21 | infinity | 1 | 1.51680 / 64.2 | filter or cover glass |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| term | surface 5 | surface 17 | surface 18 | surface 20 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.39535E-03 | 3.20312E-03 | -4.84311E-03 | 4.71454E-02 |
| x^0 y^2 | 6.87808E-04 | 5.52511E-03 | 3.28604E-03 | 4.23639E-02 |
| x^4 y^0 | -5.22762E-05 | -1.7274E-05 | -2.66148E-06 | -2.40939E-05 |
| x^2 y^2 | -1.11801E-04 | -1.01942E-06 | 8.22931E-06 | 9.73394E-05 |
| x^0 y^4 | -6.21768E-05 | 1.1987E-06 | -9.40082E-05 | -2.6352E-04 |
| x^6 y^0 | 2.89748E-07 | -2.89823E-07 | 5.26235E-07 | 8.39667E-07 |
| x^4 y^2 | 3.08295E-06 | -8.17902E-07 | 1.60203E-06 | 1.75718E-06 |
| x^2 y^4 | 2.9788E-06 | -3.53973E-07 | 2.87258E-06 | 2.10466E-05 |
| x^0 y^6 | 1.02157E-07 | 1.29778E-08 | 1.37254E-06 | -1.18372E-06 |
| x^8 y^0 | -1.58022E-09 | 0 | 0 | -1.02319E-08 |
| x^6 y^2 | -4.01969E-08 | 0 | 0 | 4.60151E-08 |
| x^4 y^4 | -1.35572E-08 | 0 | 0 | 4.27963E-07 |
| x^2 y^6 | -4.02735E-08 | 0 | 0 | -5.08139E-07 |
| x^0 y^8 | -2.2046E-09 | 0 | 0 | 1.70185E-08 |
| x^10 y^0 | -7.43875E-14 | 0 | 0 | -2.4373E-11 |
| x^8 y^2 | 1.48216E-10 | 0 | 0 | -1.17159E-09 |
| x^6 y^4 | 1.28173E-11 | 0 | 0 | -1.05547E-09 |
| x^4 y^6 | 5.93905E-11 | 0 | 0 | -4.09766E-09 |
| x^2 y^8 | 7.00388E-11 | 0 | 0 | 2.65419E-09 |
| x^0 y^10 | 8.39549E-12 | 0 | 0 | -1.19566E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.284 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the terms C1 to C66 of the freeform surfaces. Term C_j belongs to x^m y^n with j
  = ((m+n)² + m + 3n)/2 + 1. Ray tracing confirms this: with the terms, rays through 3 mm of the
  stop meet within 10 micrometers from 0 to 60 degrees along both axes, without them they miss each
  other by up to 320.
- The printed focal length `f` of 4.284 mm is that of the spheres alone, without the freeform terms.
  With the terms the focal length near the axis is 5.07 mm in x and 5.02 mm in y.
- The image is a rectangle: 8.652 mm to the side, 6.489 mm up and 10.815 mm to the corner. The half
  field is that of the corner.
