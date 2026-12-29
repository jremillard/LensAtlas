# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x smaller in x, 8x smaller in y, NA 0.5

- lens: US10007187B2/figure-4
- source: US10007187B2
- example: FIG. 4 and 5, tables 5 to 8
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.5
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer with extreme ultraviolet light. The picture is
four times smaller in x and eight times smaller in y, which lets light with a high numerical
aperture meet the mask at a small angle. By Carl Zeiss SMT, from the patent "Imaging optical
system". The mirrors are XY polynomials up to order 5, symmetric in x, and each is shifted and
tilted.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j, with
  x and y divided by the normalization radius r_norm first. The patent prints X2Y3 for x^2 y^3.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -4.418 of mirror 6
  is a tilt about x of +4.418 here, and so on.

## System

- Object at a distance of 689.272 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.5.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1).
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -731.552 | 0 | mirror | mirror 6 |
| 3 | coordinate break |  | -639.272 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -241.671 | 0 | mirror | mirror 5 |
| 6 | coordinate break |  | 1420.179 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -1500.000 | 0 | mirror | mirror 4 |
| 9 | coordinate break |  | -580.907 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 1422.356 | 0 | mirror | mirror 3 |
| 12 | coordinate break |  | 1010.728 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 661.083 | 0 | mirror | mirror 2 |
| 15 | coordinate break |  | -1110.728 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 1384.311 | 0 | mirror | mirror 1 |
| 18 | coordinate break |  | 1210.728 |  |  |
| 19 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 2.899772E+02 | 6.300046E+01 | 2.064580E+02 | 8.132829E+01 | 7.472082E+01 | 1.311311E+02 |
| x^2 y^0 | 1.697113E+00 | 4.496118E+00 | 1.030719E+01 | -4.645076E-01 | -5.243755E-01 | -3.303400E-01 |
| x^0 y^2 | 1.683950E+00 | 4.083378E+00 | 1.147196E+01 | -2.057326E-01 | -2.274245E-02 | -7.527525E-01 |
| x^2 y^1 | 1.755515E-01 | -3.170399E-01 | -1.434807E+00 | -3.583366E-02 | 1.523089E+00 | -2.593623E-03 |
| x^0 y^3 | 2.279761E-02 | 9.028788E-02 | 1.085004E+00 | 3.371920E-02 | -2.167244E+00 | -3.182409E-02 |
| x^4 y^0 | 5.443962E-02 | 4.335109E-02 | 2.308628E-01 | 9.534050E-05 | 7.127442E-02 | -8.002659E-04 |
| x^2 y^2 | 1.503579E-01 | 8.531612E-02 | 7.598943E-01 | 4.301563E-03 | -3.064519E-01 | -5.376311E-03 |
| x^0 y^4 | 5.203904E-02 | 6.130679E-02 | 2.980202E-01 | -9.145920E-04 | 7.458445E-01 | -7.154305E-03 |
| x^4 y^1 | 5.039890E-03 | -1.771794E-02 | -8.711086E-03 | 9.453851E-05 | 1.770844E-01 | -2.938545E-04 |
| x^2 y^3 | 8.907227E-03 | -1.404665E-02 | 8.302498E-04 | -2.757417E-04 | 2.079536E-01 | 2.101675E-03 |
| x^0 y^5 | 5.015844E-03 | 8.045746E-03 | 4.101109E-02 | 4.683904E-05 | -1.544216E-01 | 6.098608E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 4.418 | 0 | 0 | decenter first |
| 3 | 0 | 0 | -4.418 | 0 | 0 | tilts first |
| 4 | 0 | 99.374 | 8.837 | 0 | 0 | decenter first |
| 6 | 0 | -99.374 | -8.837 | 0 | 0 | tilts first |
| 7 | 0 | -121.476 | 1.271 | 0 | 0 | decenter first |
| 9 | 0 | 121.476 | -1.271 | 0 | 0 | tilts first |
| 10 | 0 | -185.579 | -16.249 | 0 | 0 | decenter first |
| 12 | 0 | 185.579 | 16.249 | 0 | 0 | tilts first |
| 13 | 0 | 311.769 | -8.734 | 0 | 0 | decenter first |
| 15 | 0 | -311.769 | 8.734 | 0 | 0 | tilts first |
| 16 | 0 | 482.388 | 1.361 | 0 | 0 | decenter first |
| 18 | 0 | -482.388 | -1.361 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 4 |  | 0.02 | printed | text |
| my | magnification | y | 8 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask | x | 0.125 |  | 0.001 | printed | calculated from the printed values at the wafer |
| len | distance between mask and wafer | along z | 2000 | mm | 1 | printed | sum of the printed distances |

## Printed but not compared

- The wavefront, where the patent gives it: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 15 um (rms) in the middle of the field, and within 28 um at its edges and corners. At the
  wafer that is 3.8 um and 7 um. The magnification comes out as 1/4.000 in x and 1/8.000 in y.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
