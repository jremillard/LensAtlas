# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 8x, NA 0.5

- lens: US9298100B2/figure-2
- source: US9298100B2
- example: FIG. 2, tables 1 and 2
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.5
- magnification: 0.125
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, eight times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system". The mirrors are XY polynomials
up to order 8, symmetric in x, and each is shifted and tilted. The last mirror has a hole for the
light, so the middle of the light cone is blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is 1 for all mirrors, so it
  changes nothing.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -1.258 of mirror 1
  is a tilt about x of +1.258 here, and so on.

## System

- Object at a distance of 425.420 from surface 1.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 104.03), (52, 104.03), (0, 100.03), (0, 108.03).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 5.91 deg.
- Stop: the patent puts it at mirror 3, surface 8. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 294.947 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -325.420 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 681.039 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 690.757 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 319.431 | 0 | mirror | mirror 3, stop here |
| 9 | coordinate break |  | -244.337 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 396.876 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 913.580 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 1749.322 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -620.710 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 834.214 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 660.710 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -8.972907E-01 | -2.722153E-01 | 6.009025E+00 | -2.083103E-01 | 3.438760E+01 | 3.027724E-01 |
| x^2 y^0 | -6.723739E-04 | -9.397624E-05 | -5.616960E-04 | -1.596929E-04 | 9.008585E-06 | 3.436254E-05 |
| x^0 y^2 | -7.259542E-04 | -1.245430E-04 | -4.962660E-04 | -1.209634E-04 | 2.711820E-06 | 3.328586E-05 |
| x^2 y^1 | -2.611787E-07 | 9.438147E-09 | -6.471824E-07 | -1.397345E-07 | -3.166886E-08 | 4.403654E-10 |
| x^0 y^3 | 1.848873E-07 | 2.540415E-08 | 4.939085E-07 | -1.842875E-07 | 5.311486E-09 | 6.726500E-10 |
| x^4 y^0 | -5.585253E-10 | -3.707750E-11 | -2.414232E-08 | -1.057114E-10 | 9.436063E-10 | 1.898115E-12 |
| x^2 y^2 | -1.454988E-09 | -1.447610E-10 | -4.434814E-08 | -5.420267E-11 | 1.946694E-09 | 4.974829E-12 |
| x^0 y^4 | -5.523329E-09 | -2.392090E-11 | -1.815299E-08 | 4.380159E-10 | 9.997897E-10 | 3.488151E-12 |
| x^4 y^1 | -1.364069E-12 | 1.084325E-15 | -3.114225E-11 | -1.197000E-12 | 5.182403E-14 | 4.428526E-16 |
| x^2 y^3 | 6.732062E-12 | 1.382697E-13 | 9.802932E-11 | -1.950774E-12 | 4.779360E-13 | 1.769320E-16 |
| x^0 y^5 | 3.635430E-11 | 0 | 7.767198E-11 | -1.559300E-12 | 3.401358E-13 | 4.373202E-16 |
| x^6 y^0 | -2.750390E-15 | -9.087823E-17 | -9.415776E-13 | -4.463189E-16 | 1.620585E-15 | 9.932173E-19 |
| x^4 y^2 | 2.324635E-14 | -5.352295E-17 | -3.094331E-12 | 7.684993E-15 | 5.526453E-15 | 3.332327E-18 |
| x^2 y^4 | 3.956161E-15 | -2.030722E-16 | -3.217471E-12 | 3.107748E-15 | 5.847027E-15 | 3.759258E-18 |
| x^0 y^6 | -1.092384E-13 | -8.567898E-17 | -7.281446E-13 | -7.204126E-16 | 1.552120E-15 | 1.038153E-18 |
| x^6 y^1 | -1.179589E-16 | 4.377060E-19 | -1.789065E-16 | -1.451963E-19 | 3.245847E-19 | 1.324484E-22 |
| x^4 y^3 | -2.570887E-16 | 0 | 1.023466E-14 | -4.269245E-17 | 1.564405E-18 | -9.051915E-22 |
| x^2 y^5 | -8.917936E-17 | 7.695621E-21 | 1.492914E-14 | -1.217398E-17 | 2.326082E-18 | -1.811267E-22 |
| x^0 y^7 | 1.236168E-16 | 0 | 4.771084E-15 | 5.163018E-18 | 7.533041E-19 | 2.904675E-22 |
| x^8 y^0 | 7.305784E-20 | -2.087892E-22 | -4.992347E-17 | -9.852110E-22 | 5.510114E-21 | -9.878544E-26 |
| x^6 y^2 | 6.107242E-19 | -8.775175E-22 | -2.298856E-16 | -2.713369E-20 | 2.453885E-20 | 6.254655E-25 |
| x^4 y^4 | 5.443174E-19 | -2.629666E-22 | -3.296922E-16 | 3.809184E-20 | 3.817638E-20 | 4.270350E-24 |
| x^2 y^6 | -6.091249E-19 | -8.692919E-23 | -1.689920E-16 | 3.730606E-21 | 2.483560E-20 | 4.657493E-24 |
| x^0 y^8 | -2.536724E-19 | 8.059798E-24 | -2.318537E-17 | -7.839829E-21 | 6.692413E-21 | 1.504196E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 68.139 | 1.258 | 0 | 0 | decenter first |
| 3 | 0 | -68.139 | -1.258 | 0 | 0 | tilts first |
| 4 | 0 | -264.855 | -25.000 | 0 | 0 | decenter first |
| 6 | 0 | 264.855 | 25.000 | 0 | 0 | tilts first |
| 7 | 0 | 176.907 | -1.304 | 0 | 0 | decenter first |
| 9 | 0 | -176.907 | 1.304 | 0 | 0 | tilts first |
| 10 | 0 | -28.983 | -25.000 | 0 | 0 | decenter first |
| 12 | 0 | 28.983 | 25.000 | 0 | 0 | tilts first |
| 13 | 0 | 101.914 | -0.098 | 0 | 0 | decenter first |
| 15 | 0 | -101.914 | 0.098 | 0 | 0 | tilts first |
| 16 | 0 | 97.590 | -0.498 | 0 | 0 | decenter first |
| 18 | 0 | -97.590 | 0.498 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.5 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 0.42 | mm | 0.5 | printed | text |
| len | distance between mask and wafer | along z | 1500 | mm | 1 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 5.9 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 3.7 um (rms) in the middle of the field, and within 3.7 um at its edges and corners. At the
  wafer that is 0.46 um and 0.47 um. The magnification comes out as 1/8.000 in x and 1/8.000 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
