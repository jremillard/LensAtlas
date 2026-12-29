# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.5, second design

- lens: US10481500B2/figure-3
- source: US10481500B2
- example: FIG. 3, tables 4 to 5
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.5
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system and projection exposure
installation for microlithography with an imaging optical system of this type". The mirrors are XY
polynomials up to order 5, symmetric in x, and each is shifted and tilted. The last mirror has a
hole for the light, so the middle of the light cone is blocked. The fifth mirror has no hole, unlike
in most systems of this kind.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is 1 for all mirrors here,
  so x and y stay as they are. For mirror 4 the patent prints 0.000000E+00, which cannot be meant:
  one cannot divide by it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" 1.129 of mirror 1 is
  a tilt about x of -1.129 here, and so on.

## System

- Object at a distance of 986.270 from surface 1.
- Numerical aperture at the object 0.125.
- Fields, object height in mm as (x, y): (0, 106.7), (52, 106.7), (0, 102.7), (0, 110.7).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -8.19 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -815.021 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -716.283 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -1692.737 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 1034.499 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 805.634 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -904.485 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 1745.655 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1800.135 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 186.402 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -695.651 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 818.011 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 795.967 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -1.238679E-01 | -1.791231E+01 | -1.198325E+00 | -2.530823E-01 | -1.020467E-02 | 5.662681E-02 |
| x^2 y^0 | 1.225388E-04 | -1.219365E-03 | -9.215303E-04 | -2.476431E-04 | -1.451018E-03 | -6.707230E-06 |
| x^0 y^2 | 3.086233E-04 | 3.281365E-04 | -2.291446E-04 | 5.508666E-05 | -1.225948E-03 | -2.358417E-06 |
| x^2 y^1 | 3.520023E-08 | -2.237558E-06 | 4.383580E-08 | -5.980784E-10 | 1.944652E-06 | 5.208464E-10 |
| x^0 y^3 | -3.914904E-09 | 8.665292E-08 | 3.997990E-07 | 5.130872E-09 | -9.275351E-07 | -5.831866E-09 |
| x^4 y^0 | 5.262082E-11 | -5.336536E-08 | 2.120561E-11 | -2.198962E-11 | -7.191540E-09 | 6.478133E-13 |
| x^2 y^2 | 1.459216E-10 | -7.004312E-10 | 5.077070E-10 | 1.326969E-10 | -1.229590E-08 | -1.283249E-12 |
| x^0 y^4 | 1.690794E-10 | -3.956379E-10 | 6.068550E-10 | 2.595291E-11 | -4.780182E-09 | -3.237182E-12 |
| x^4 y^1 | -2.099690E-14 | -1.842852E-11 | 1.225213E-13 | 1.180341E-13 | 1.310535E-11 | -2.534706E-15 |
| x^2 y^3 | 3.021789E-14 | -1.362668E-11 | -4.690792E-13 | -1.357904E-13 | 1.637678E-11 | -8.678287E-16 |
| x^0 y^5 | 1.894306E-13 | 2.933573E-13 | -6.894643E-12 | -5.680668E-14 | -6.265372E-12 | -1.795660E-15 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -28.611 | -1.129 | 0 | 0 | decenter first |
| 3 | 0 | 28.611 | 1.129 | 0 | 0 | tilts first |
| 4 | 0 | -158.244 | -0.021 | 0 | 0 | decenter first |
| 6 | 0 | 158.244 | 0.021 | 0 | 0 | tilts first |
| 7 | 0 | -344.671 | 3.156 | 0 | 0 | decenter first |
| 9 | 0 | 344.671 | -3.156 | 0 | 0 | tilts first |
| 10 | 0 | -406.391 | -6.560 | 0 | 0 | decenter first |
| 12 | 0 | 406.391 | 6.560 | 0 | 0 | tilts first |
| 13 | 0 | -114.284 | -9.217 | 0 | 0 | decenter first |
| 15 | 0 | 114.284 | 9.217 | 0 | 0 | tilts first |
| 16 | 0 | -227.166 | -4.608 | 0 | 0 | decenter first |
| 18 | 0 | 227.166 | 4.608 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.5 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 8 | deg | 0.5 | printed | table 8, main beam angle in the reticle |
| len | distance between mask and wafer | along z | 2300 | mm | 1 | printed | table 8, overall length |

## Printed but not compared

- The error of the wavefront, the distortion and the coatings, where the patent gives them: see
  text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 11 um (rms) in the middle of the field, and within 23 um at its edges and corners. At the
  wafer that is 2.8 um and 5.8 um. The magnification comes out as 1/3.999 in x and 1/4.003 in y.
- The place of the field is not printed. It was found by tracing: the picture is sharp there, and
  gets worse quickly on both sides of it.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
