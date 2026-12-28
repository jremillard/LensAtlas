# Projector zoom lens with 4 freeform surfaces, f 47.2 to 73.2 mm, f/2.51

- lens: US6452727B1/example-4
- source: US6452727B1
- example: numerical example 4
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere, freeform Zernike, decentered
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
into a trapezoid. R1, r2, r17 and r18, both faces of the first and of the last lens, are freeform,
not round, and take out the distortion. The lens is written from the screen to the panel. A negative
group and a positive group move for zooming. The last lens and the glass block stand still.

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
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at infinity.
- Entrance pupil diameter 18.80.
- Stop: surface 14.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (10, 0), (0, 19.72), (15.63, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

| position | focal length | F number | entrance pupil diameter | d10 | d20 | d28 |
|---|---|---|---|---|---|---|
| 1 | 47.2 | 2.51 | 18.80 | 15.99 | 40.59 | 9.11 |
| 2 | 73.2 | 3.60 | 20.33 | 3.00 | 90.11 | 7.26 |

Position 1 is the wide end, 2 the telephoto end. d28 is not printed. It was worked out: with it a screen very far away is sharp. The entrance pupil diameter is the focal length divided by the F number.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | Zernike | 64.51612903225806 | 0 | 1.492 / 57.4 | c = 1.550e-02 printed, r1 in the patent |
| 3 | coordinate break |  | 4.20 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | 27.662517289073303 | 0 | air | c = 3.615e-02 printed, r2 in the patent |
| 6 | coordinate break |  | 22.46 |  |  |
| 7 | sphere | -23.833 | 2.00 | 1.581 / 40.8 | r3 in the patent |
| 8 | sphere | 68.512 | 0.82 | air | r4 in the patent |
| 9 | sphere | 81.776 | 4.63 | 1.805 / 25.4 | r5 in the patent |
| 10 | sphere | -75.185 | d10 | air | r6 in the patent |
| 11 | sphere | -6266.770 | 3.27 | 1.603 / 60.7 | r7 in the patent |
| 12 | sphere | -107.530 | 0.20 | air | r8 in the patent |
| 13 | sphere | 42.619 | 7.11 | 1.639 / 55.4 | r9 in the patent |
| 14 | sphere | -550.693 | 17.56 | air | stop, r10 in the patent |
| 15 | sphere | -52.483 | 2.50 | 1.741 / 27.8 | r11 in the patent |
| 16 | sphere | 45.852 | 0.80 | air | r12 in the patent |
| 17 | sphere | 64.287 | 4.47 | 1.492 / 57.4 | r13 in the patent |
| 18 | even asphere | -288.6002886002886 | 4.28 | air | c = -3.465e-03 printed, r14 in the patent |
| 19 | sphere | 99.741 | 9.43 | 1.516 / 64.1 | r15 in the patent |
| 20 | sphere | -42.096 | d20 | air | r16 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | Zernike | 1559.5757953836558 | 0 | 1.516 / 64.1 | c = 6.412e-04 printed, r17 in the patent |
| 23 | coordinate break |  | 5.83 |  |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | Zernike | -78.49293563579278 | 0 | air | c = -1.274e-02 printed, r18 in the patent |
| 26 | coordinate break |  | 9.98 |  |  |
| 27 | sphere | infinity | 40.00 | 1.516 / 64.1 | r19 in the patent |
| 28 | sphere | infinity | d28 | air | r20 in the patent |
| 29 | sphere | infinity |  | air | image, the liquid crystal panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | -1.157e+01 | 4.676e-06 | 1.461e-09 | -4.218e-12 | -2.289e-16 | 0.000e+00 |

| term | surface 2 | surface 5 | surface 22 | surface 25 |
|---|---|---|---|---|
| K | 5.961e+00 | 0 | 0 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z3 | 6.129e-03 |  |  |  |
| Z4 | -3.581e-06 |  |  |  |
| Z5 | 2.009e-04 | 1.658e-04 | 3.949e-04 | 5.047e-04 |
| Z9 | -3.693e-07 | -2.011e-06 | -3.517e-06 | -3.272e-06 |
| Z10 | 7.064e-07 | 7.746e-07 | 1.393e-06 | 4.507e-07 |
| Z11 | 4.792e-07 | 5.342e-07 | 3.622e-07 | 4.402e-07 |
| Z12 | 2.189e-08 | 1.973e-08 | 1.017e-08 | 1.430e-08 |
| Z13 | 2.960e-07 | -1.911e-07 | 1.276e-07 | 3.482e-07 |
| Z23 | 1.450e-11 | 1.228e-10 | 1.745e-10 | 1.704e-10 |
| Z24 | -6.346e-12 | -1.137e-14 | -2.981e-11 | -2.876e-11 |
| Z25 | -6.194e-11 | -1.873e-10 | 4.313e-11 | 3.458e-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -0.11 | -0.06 | 0 | 0 | decenter first |
| 3 | 0 | 0.11 | 0.06 | 0 | 0 | tilts first |
| 4 | 0 | -0.06 | 0.50 | 0 | 0 | decenter first |
| 6 | 0 | 0.06 | -0.50 | 0 | 0 | tilts first |
| 21 | 0 | 1.36 | 1.32 | 0 | 0 | decenter first |
| 23 | 0 | -1.36 | -1.32 | 0 | 0 | tilts first |
| 24 | 0 | 1.64 | -0.02 | 0 | 0 | decenter first |
| 26 | 0 | -1.64 | 0.02 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length | position 1, close to the axis | 47.2 | mm | 1.1 | printed | head of the table |
| f2 | focal length | position 2, close to the axis | 73.2 | mm | 1.1 | printed | head of the table |

## Printed but not compared

- Plots of the blur and of the distortion of a grid, FIG. 14 to 16. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All light of the axis and of fields up to 20 degrees in x and y (15 degrees at the
  telephoto end) comes to a point to about 0.03 mm RMS, and to 0.08 mm at the edge.
- The focal lengths come out as 48.2 and 74.2 mm, 1 to 2 % longer than printed.
- The patent gives the curvature c = 1/radius of the aspheres, with four digits. The radius here is
  1/c with all digits, so nothing is lost.
- The place of the stop is not printed. Surface r10 is used here: then the light meets the panel
  almost along the axis in both positions, as in the drawings. The distance to the screen and the
  size and shift of the panel are not printed either.
- The patent writes p9 = 3x²y + 3y³ - 2y and so on. In p23 the term 30x²y stands for 30x²y², and in
  p25 the term 60x²y⁴ of the second group stands for 60x²y², and the last 1 has the sign + instead
  of -. The last one only moves the surface by the tiny coefficient.
- The axis of the lens makes an angle of 8 degrees with the normal of the screen in this example.
  The center of the panel is 534.5 mm below the normal.
- The decentering table gives dy and the angle β for four surfaces. The sign of β is taken as
  positive when the surface turns counterclockwise, seen with z to the right and y up. With the
  opposite sign the ray along the axis misses the middle of the panel by 0.5 to 0.7 mm instead of
  0.05 mm, and the picture is less sharp.
- One coefficient of r17 is labeled 213 for z13.
