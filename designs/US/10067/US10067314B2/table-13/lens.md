# Wide-angle lens, 10 elements, 2.707 mm, f/3.6

- lens: US10067314B2/table-13
- source: US10067314B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.707
- f_number: 3.6
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens
system and camera system including the lens system". It has 10 elements and 3 freeform surfaces. The
focal length is 2.707 mm at f/3.6, with a half field of 90 degrees.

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
| 1 | 43.473 | 2.3 | 1.80127 / 41.3 | element 1 |
| 2 | 13.707 | 6.445 | air |  |
| 3 | 135.801 | 1.1 | 1.62000 / 63.0 | element 2 |
| 4 | 10.292 | 5 | air |  |
| 5 | -11.261 | 12 | 1.56943 / 65.2 | element 3, freeform |
| 6 | -28.446 | 14.024 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 12.764 | 1.307 | 1.74120 / 27.5 | element 4 |
| 9 | -34.230 | 3.692 | air |  |
| 10 | -12.373 | 0.8 | 1.83562 / 27.6 | element 5 |
| 11 | 9.283 | 4.108 | 1.62410 / 62.5 | element 6 |
| 12 | -14.842 | 0.15 | air |  |
| 13 | 13.629 | 3.3 | 1.57831 / 64.8 | element 7 |
| 14 | -29.310 | 0.647 | air |  |
| 15 | -26.467 | 0.8 | 1.85000 / 24.0 | element 8 |
| 16 | 15.777 | 3 | air |  |
| 17 | 11.113 | 1.75 | 1.59428 / 38.1 | element 9 |
| 18 | 11.871 | 1.104 | air |  |
| 19 | 11.783 | 7.598 | 1.72497 / 54.0 | element 10, freeform |
| 20 | -11.030 | 2.376 | air | freeform |
| 21 | infinity | 2 | 1.51680 / 64.2 | filter or cover glass |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| term | surface 5 | surface 19 | surface 20 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 2.55287E-02 | -1.13349E-02 | 1.50182E-03 |
| x^0 y^2 | 2.00087E-02 | -6.11651E-04 | 2.36933E-02 |
| x^4 y^0 | 2.17266E-04 | -2.5723E-05 | 9.59499E-04 |
| x^2 y^2 | 6.65171E-04 | 3.12939E-04 | 2.98163E-03 |
| x^0 y^4 | 6.02073E-05 | -5.44493E-05 | 3.38829E-04 |
| x^6 y^0 | -8.5643E-07 | 3.01759E-07 | -4.32922E-06 |
| x^4 y^2 | -5.36751E-06 | -6.48819E-07 | 3.04337E-06 |
| x^2 y^4 | -1.27011E-05 | -9.33772E-06 | -1.78085E-05 |
| x^0 y^6 | -1.73128E-06 | -6.5399E-06 | -1.50889E-05 |
| x^8 y^0 | 6.24952E-09 | -2.23286E-08 | 4.76835E-08 |
| x^6 y^2 | 4.02629E-08 | -9.30232E-09 | 6.89424E-08 |
| x^4 y^4 | 2.36062E-07 | -2.00479E-07 | -8.51338E-07 |
| x^2 y^6 | 2.57284E-07 | 1.49605E-07 | -1.12981E-06 |
| x^0 y^8 | 1.74079E-08 | 9.43157E-08 | 1.71276E-07 |
| x^10 y^0 | 4.0137E-11 | -2.44691E-11 | -4.08048E-10 |
| x^8 y^2 | 1.14336E-10 | -2.95354E-10 | -6.80238E-10 |
| x^6 y^4 | 2.76824E-10 | -6.36479E-09 | -1.12218E-08 |
| x^4 y^6 | -5.21768E-09 | 1.89019E-08 | 6.44663E-08 |
| x^2 y^8 | -3.58208E-09 | -1.28923E-08 | 1.07072E-08 |
| x^0 y^10 | -2.92313E-11 | -2.08727E-09 | -7.59494E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.707 | mm | 0.0108 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the terms C1 to C66 of the freeform surfaces. Term C_j belongs to x^m y^n with j
  = ((m+n)² + m + 3n)/2 + 1. Ray tracing confirms this: with the terms, rays through 3 mm of the
  stop meet within 9 micrometers from 0 to 60 degrees along both axes, without them they miss each
  other by up to 410.
- The printed focal length `f` of 2.707 mm is that of the spheres alone, without the freeform terms.
  With the terms the focal length near the axis is 3.94 mm in x and 3.91 mm in y.
- The image is a rectangle: 9.673 mm to the side, 4.837 mm up and 10.815 mm to the corner. The half
  field is that of the corner.
