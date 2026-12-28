# Zoom lens with two sliding freeform lenses, 15 elements, 4.6 to 83 mm, f/2.1 to f/4.3

- lens: US12181647B2/example-3
- source: US12181647B2
- example: example 3, tables 11 to 15
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere, freeform XY polynomial, decentered
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6397, 18.8575, 82.7243
- f_number: 2.081, 3.883, 4.319
- half_field_deg: 1.4 to 37.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a range of 18 times for video cameras by Sony, from the patent "Variable focal
distance lens system and imaging device". Two thin freeform lenses near the stop, XY polynomials up
to order 9, slide in opposite directions across the axis and change their power. Three other groups
move along the axis. The printed focal lengths in x and y test the freeform terms.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 21, diameter 8.207 in position 1; the table has the others.
- Fields, field angle in deg as (x, y): (0, 0), (33.89, 20.70), (33.89, -20.70).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 39, plane.

| position | focal length in y (mm) | F-number in y | d5 | d12 | d21 | d26 | d28 | d30 | y13 | y17 | stop diameter |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6397 | 2.081 | 0.8456 | 20.0465 | 12.5095 | 4.2175 | 3.1276 | 3.5219 | 0 | 0 | 8.207 |
| 2 | 18.8575 | 3.883 | 11.4358 | 9.4563 | 5.8838 | 2.3665 | 4.9025 | 10.2238 | -8.0000 | 8.0000 | 6.917 |
| 3 | 82.7243 | 4.319 | 19.8921 | 1.0000 | 2.7000 | 1.6300 | 8.5866 | 10.4600 | -16.0000 | 16.0000 | 8.011 |

The spaces d and the shifts y change with the zoom. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 44.87639 | 1.000 | 1.90313 / 31.32 |  |
| 2 | sphere | 20.59631 | 4.487 | 1.49700 / 81.61 |  |
| 3 | sphere | 456.31757 | 0.150 | air |  |
| 4 | sphere | 23.61863 | 3.146 | 1.72916 / 54.76 |  |
| 5 | sphere | 646.45580 | d5 | air |  |
| 6 | even asphere | -180.00000 | 0.500 | 1.88202 / 37.22 |  |
| 7 | even asphere | 11.8900 | 2.453 | air |  |
| 8 | sphere | -18.63701 | 0.400 | 1.83500 / 42.98 |  |
| 9 | sphere | 22.91574 | 1.887 | 1.94595 / 17.98 |  |
| 10 | sphere | -23.4748 | 0.678 | air |  |
| 11 | sphere | -11.80000 | 0.400 | 1.80420 / 46.50 |  |
| 12 | sphere | 500.00000 | d12 | air |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0.300 | 1.51680 / 64.20 | freeform lens A, surface 13 in the patent |
| 15 | sphere | infinity | 0 | air | freeform lens A, surface 14 in the patent |
| 16 | coordinate break |  | 0.700 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0.300 | 1.51680 / 64.20 | freeform lens B, surface 15 in the patent |
| 19 | sphere | infinity | 0 | air | freeform lens B, surface 16 in the patent |
| 20 | coordinate break |  | 0.200 |  |  |
| 21 | sphere | infinity | d21 | air | stop, surface 17 in the patent |
| 22 | even asphere | 14.50000 | 2.800 | 1.59201 / 67.02 | surface 18 in the patent |
| 23 | even asphere | -62.60442 | 0.2000 | air | surface 19 in the patent |
| 24 | sphere | 14.0000 | 2.617 | 1.56849 / 71.72 | surface 20 in the patent |
| 25 | sphere | 414.00630 | 0.500 | 1.91716 / 25.60 | surface 21 in the patent |
| 26 | sphere | 22.66530 | d26 | air | surface 22 in the patent |
| 27 | even asphere | 16.83065 | 2.500 | 1.49700 / 81.61 | surface 23 in the patent |
| 28 | even asphere | -19.55617 | d28 | air | surface 24 in the patent |
| 29 | even asphere | -124.55545 | 0.400 | 1.80420 / 46.50 | surface 25 in the patent |
| 30 | even asphere | 11.50000 | d30 | air | surface 26 in the patent |
| 31 | even asphere | -50.00000 | 1.310 | 1.55332 / 71.68 | surface 27 in the patent |
| 32 | even asphere | -23.61978 | 1.050 | air | surface 28 in the patent |
| 33 | sphere | infinity | 0.300 | 1.51680 / 64.20 | filter or cover glass, surface 29 in the patent |
| 34 | sphere | infinity | 1.750 | air | filter or cover glass, surface 30 in the patent |
| 35 | sphere | infinity | 0.750 | 1.51680 / 64.20 | filter or cover glass, surface 31 in the patent |
| 36 | sphere | infinity | 0.700 | air | filter or cover glass, surface 32 in the patent |
| 37 | sphere | infinity | 0.500 | 1.51680 / 64.20 | filter or cover glass, surface 33 in the patent |
| 38 | sphere | infinity | 0.800 | air | filter or cover glass, surface 34 in the patent |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0.269741E-03 | -0.322108E-05 | 0.144199E-07 | 0 |
| 7 | 0 | 0.256481E-03 | -0.181160E-05 | 0.138319E-06 | -0.284711E-08 |
| 22 | 0 | -0.274661E-04 | -0.141646E-06 | 0.770396E-08 | 0 |
| 23 | 0 | 0.299897E-05 | 0.284392E-06 | 0.581550E-08 | 0 |
| 27 | 0 | -0.247856E-03 | 0.368344E-07 | 0.459418E-07 | 0 |
| 28 | 0 | 0.439239E-04 | -0.245655E-07 | 0.478099E-07 | 0 |
| 29 | 0 | -0.248457E-03 | 0.816196E-05 | 0.277077E-07 | 0 |
| 30 | 0 | -0.310579E-03 | 0.517451E-05 | 0.251468E-06 | 0 |
| 31 | 0 | 0.988248E-03 | -0.162739E-04 | 0.669024E-06 | -0.794752E-08 |
| 32 | 0 | 0.180000E-02 | -0.141685E-04 | 0.988446E-06 | -0.156939E-08 |

| term | surface 14 | surface 18 |
|---|---|---|
| K | 0 | 0 |
| x^0 y^1 | 5.3914E-03 | -5.3914E-03 |
| x^2 y^0 | -1.1037E-03 | -1.1037E-03 |
| x^0 y^2 | -1.1210E-03 | -1.1210E-03 |
| x^2 y^1 | 4.2496E-05 | -4.2496E-05 |
| x^0 y^3 | 3.8036E-05 | -3.8036E-05 |
| x^4 y^0 | -1.3862E-05 | -1.3862E-05 |
| x^2 y^2 | -2.3057E-05 | -2.3057E-05 |
| x^0 y^4 | -9.9435E-06 | -9.9435E-06 |
| x^4 y^1 | 4.9568E-06 | -4.9568E-06 |
| x^2 y^3 | 3.0226E-06 | -3.0226E-06 |
| x^0 y^5 | 1.0913E-06 | -1.0913E-06 |
| x^6 y^0 | 1.7991E-07 | 1.7991E-07 |
| x^4 y^2 | -5.8445E-07 | -5.8445E-07 |
| x^2 y^4 | -1.4889E-07 | -1.4889E-07 |
| x^0 y^6 | -6.8006E-08 | -6.8006E-08 |
| x^6 y^1 | 2.9180E-09 | -2.9180E-09 |
| x^4 y^3 | 3.8244E-08 | -3.8244E-08 |
| x^2 y^5 | 3.0586E-10 | -3.0586E-10 |
| x^0 y^7 | 2.5787E-09 | -2.5787E-09 |
| x^8 y^0 | -8.0657E-09 | -8.0657E-09 |
| x^6 y^2 | -7.1570E-09 | -7.1570E-09 |
| x^4 y^4 | -1.5730E-09 | -1.5730E-09 |
| x^2 y^6 | 1.9756E-10 | 1.9756E-10 |
| x^0 y^8 | -5.9760E-11 | -5.9760E-11 |
| x^8 y^1 | 9.7218E-10 | -9.7218E-10 |
| x^6 y^3 | 3.8391E-10 | -3.8391E-10 |
| x^4 y^5 | 3.1736E-11 | -3.1736E-11 |
| x^2 y^7 | -4.2759E-12 | 4.2759E-12 |
| x^0 y^9 | 6.9787E-13 | -6.9787E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 13 | 0 | y13 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -y13 | 0 | 0 | 0 | decenter first |
| 17 | 0 | y17 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -y17 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx1 | focal length in x | position 1 | 4.6392 | mm | 0.0232 | printed | table 12 |
| fx2 | focal length in x | position 2 | 18.8781 | mm | 0.0944 | printed | table 12 |
| fx3 | focal length in x | position 3 | 82.8120 | mm | 0.414 | printed | table 12 |
| fy1 | focal length in y | position 1 | 4.6397 | mm | 0.0232 | printed | table 12 |
| fy2 | focal length in y | position 2 | 18.8575 | mm | 0.0943 | printed | table 12 |
| fy3 | focal length in y | position 3 | 82.7243 | mm | 0.414 | printed | table 12 |
| Fx1 | F-number in x | position 1 | 2.081 |  | 0.042 | printed | table 12 |
| Fx2 | F-number in x | position 2 | 3.887 |  | 0.078 | printed | table 12 |
| Fx3 | F-number in x | position 3 | 4.324 |  | 0.086 | printed | table 12 |
| Fy1 | F-number in y | position 1 | 2.081 |  | 0.042 | printed | table 12 |
| Fy2 | F-number in y | position 2 | 3.883 |  | 0.078 | printed | table 12 |
| Fy3 | F-number in y | position 3 | 4.319 |  | 0.086 | printed | table 12 |

## Printed but not compared

- Values of the conditional expressions; distortion grids; spot diagrams. See [text.md](../text.md)
  and the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. It gives the printed focal lengths in all three positions within 0.3%, and the F-numbers
  within about 1%.
- The fields above belong to position 1. In position 3 the figure with the spots has (2.145, 1.206)
  and (2.145, -1.206).
- The second freeform lens is the first one turned by 180 deg about the axis, so each coefficient is
  printed twice, with the sign of the odd powers of y reversed. This shows most misprints.
- Corrected: the term A10 of surface 23 is zero. The patent prints 0.000060E+00. With 6E-05 no light
  would come to a picture; all neighbors in the column print 0.000000E+00.
- The spaces for an object at 800 mm are in the text, but not here.
