# Projector zoom lens with one freeform surface, f 47.2 to 73.2 mm, f/2.51

- lens: US6452727B1/example-1
- source: US6452727B1
- example: numerical example 1
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere, freeform Zernike
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 47.2
- f_number: 2.51
- half_field_deg: 15.63 in x, 19.72 in y
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a projector that stands below its screen, from the patent "Projection
lens". The panel sits beside the axis, so the picture lands higher on the screen without turning
into a trapezoid. R1, the first surface, is freeform, not round, and takes out the distortion. The
lens is written from the screen to the panel. A negative group and a positive group move for
zooming. The last lens and the glass block stand still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Zernike terms: the sum of the coefficients times p_j is added to the conic, with x and y in mm
  (r_norm is 1). p2 = x, p3 = y, p4 = x² - y², p5 = 2r² - 1, p9 = 3r²y - 2y, p10 = 3x²y - y³, p11 =
  x⁴ - 6x²y² + y⁴, p12 = 4x⁴ - 4y⁴ - 3x² + 3y², p13 = 6r⁴ - 6r² + 1, p23 = 6x⁶ - 30x⁴y² - 30x²y⁴ +
  6y⁶ - 5x⁴ + 30x²y² - 5y⁴, p24 = 15x⁶ + 15x⁴y² - 15x²y⁴ - 15y⁶ - 20x⁴ + 20y⁴ + 6x² - 6y², p25 =
  20r⁶ - 30r⁴ + 12r² - 1. This is the order of CODE V, `codev`.

## System

- Object at infinity.
- Entrance pupil diameter 18.80.
- Stop: surface 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (10, 0), (0, 19.72), (15.63, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 21, plane.

| position | focal length | F number | entrance pupil diameter | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 47.2 | 2.51 | 18.80 | 15.56 | 39.48 | 8.93 |
| 2 | 73.2 | 3.69 | 19.84 | 3.00 | 90.96 | 7.06 |

Position 1 is the wide end, 2 the telephoto end. d20 is not printed. It was worked out: with it a screen very far away is sharp. The entrance pupil diameter is the focal length divided by the F number.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | Zernike | 56.72149744753261 | 4.20 | 1.492 / 57.4 | c = 1.763e-02 printed |
| 2 | sphere | 26.141 | 24.99 | air |  |
| 3 | sphere | -24.377 | 2.00 | 1.581 / 40.8 |  |
| 4 | sphere | 63.361 | 0.18 | air |  |
| 5 | sphere | 66.940 | 4.28 | 1.805 / 25.4 |  |
| 6 | sphere | -84.774 | d6 | air |  |
| 7 | sphere | 894.781 | 3.58 | 1.603 / 60.7 |  |
| 8 | sphere | -91.106 | 0.20 | air |  |
| 9 | sphere | 42.480 | 5.15 | 1.639 / 55.4 |  |
| 10 | sphere | 367.733 | 20.58 | air | stop |
| 11 | sphere | -56.665 | 2.50 | 1.741 / 27.8 |  |
| 12 | sphere | 45.375 | 1.02 | air |  |
| 13 | sphere | 69.625 | 4.31 | 1.492 / 57.4 |  |
| 14 | even asphere | -378.6444528587656 | 2.98 | air | c = -2.641e-03 printed |
| 15 | sphere | 84.679 | 9.45 | 1.516 / 64.1 |  |
| 16 | sphere | -40.811 | d16 | air |  |
| 17 | sphere | 111.360 | 6.00 | 1.516 / 64.1 |  |
| 18 | sphere | -216.146 | 9.98 | air |  |
| 19 | sphere | infinity | 40.00 | 1.516 / 64.1 |  |
| 20 | sphere | infinity | d20 | air |  |
| 21 | sphere | infinity |  | air | image, the liquid crystal panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -1.345e+01 | 4.626e-06 | 1.900e-10 | 7.502e-13 | -8.734e-15 | 0.000e+00 |

| term | surface 1 |
|---|---|
| K | 3.886e+00 |
| r_norm | 1 |
| order | codev |
| Z4 | -9.177e-07 |
| Z5 | 2.131e-05 |
| Z11 | 3.457e-09 |
| Z12 | 1.826e-09 |
| Z13 | 3.898e-07 |
| Z23 | -3.750e-12 |
| Z24 | -1.587e-12 |
| Z25 | -2.517e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length | position 1, close to the axis | 47.2 | mm | 1.1 | printed | head of the table |
| f2 | focal length | position 2, close to the axis | 73.2 | mm | 1.1 | printed | head of the table |

## Printed but not compared

- Plots of the blur and of the distortion of a grid, FIG. 5 to 7. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All light of the axis and of fields up to 20 degrees in x and y (15 degrees at the
  telephoto end) comes to a point to about 0.03 mm RMS, and to 0.08 mm at the edge.
- The focal lengths come out as 47.7 and 73.5 mm, 1 to 2 % longer than printed.
- The patent gives the curvature c = 1/radius of the aspheres, with four digits. The radius here is
  1/c with all digits, so nothing is lost.
- The place of the stop is not printed. Surface r10 is used here: then the light meets the panel
  almost along the axis in both positions, as in the drawings. The distance to the screen and the
  size and shift of the panel are not printed either.
- The patent writes p9 = 3x²y + 3y³ - 2y and so on. In p23 the term 30x²y stands for 30x²y², and in
  p25 the term 60x²y⁴ of the second group stands for 60x²y², and the last 1 has the sign + instead
  of -. The last one only moves the surface by the tiny coefficient.
