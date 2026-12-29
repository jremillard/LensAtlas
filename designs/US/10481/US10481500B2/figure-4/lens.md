# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.5, third design

- lens: US10481500B2/figure-4
- source: US10481500B2
- example: FIG. 4, tables 6 to 7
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
  so x and y stay as they are. For mirror 2 the patent prints 0.000000E+00, which cannot be meant:
  one cannot divide by it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -3.535 of mirror 1
  is a tilt about x of +3.535 here, and so on.

## System

- Object at a distance of 485.884 from surface 1.
- Numerical aperture at the object 0.125.
- Fields, object height in mm as (x, y): (0, 98.87), (52, 98.87), (0, 94.87), (0, 102.87).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 7.71 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 573.309 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -385.884 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 856.474 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 1014.613 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -619.480 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -508.729 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 601.504 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1294.117 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 256.986 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -685.388 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 838.548 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 785.387 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -5.356880E-02 | 8.027989E-02 | 2.215137E+00 | -5.038784E-01 | 4.907814E-02 | 1.120410E-01 |
| x^2 y^0 | -4.675062E-04 | -2.669898E-05 | 1.839305E-03 | -2.126518E-04 | -9.700568E-04 | 7.232599E-06 |
| x^0 y^2 | -1.320900E-03 | -5.452804E-04 | 7.818071E-04 | -4.431611E-04 | -8.012468E-04 | 1.044012E-05 |
| x^2 y^1 | 1.229247E-06 | 4.121203E-07 | -2.381957E-06 | -9.694733E-08 | -1.199882E-06 | -5.510251E-09 |
| x^0 y^3 | -7.423640E-08 | -8.613636E-08 | 4.979224E-08 | -2.077214E-08 | 1.739231E-07 | -1.476529E-09 |
| x^4 y^0 | -2.550932E-10 | -5.351417E-11 | 1.281481E-08 | -4.388472E-11 | -2.188996E-09 | 2.529523E-13 |
| x^2 y^2 | -2.178964E-10 | -2.067816E-10 | 8.488864E-09 | -1.254954E-10 | -2.292180E-09 | 2.688243E-13 |
| x^0 y^4 | -8.677437E-10 | -8.009019E-10 | 1.878436E-09 | -1.372181E-10 | -1.320127E-09 | 1.277954E-12 |
| x^4 y^1 | -3.215827E-13 | 1.670802E-13 | -1.372762E-10 | 4.754789E-14 | -6.365774E-12 | -2.679463E-16 |
| x^2 y^3 | -1.228117E-12 | 3.874349E-13 | -2.437182E-11 | -1.718101E-13 | -6.070058E-12 | -1.679816E-15 |
| x^0 y^5 | -1.148542E-13 | 2.500543E-13 | 1.577671E-12 | 5.427575E-13 | -6.442309E-12 | -1.838497E-15 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 172.287 | 3.535 | 0 | 0 | decenter first |
| 3 | 0 | -172.287 | -3.535 | 0 | 0 | tilts first |
| 4 | 0 | 276.185 | 5.840 | 0 | 0 | decenter first |
| 6 | 0 | -276.185 | -5.840 | 0 | 0 | tilts first |
| 7 | 0 | 336.270 | -10.868 | 0 | 0 | decenter first |
| 9 | 0 | -336.270 | 10.868 | 0 | 0 | tilts first |
| 10 | 0 | 167.562 | -13.825 | 0 | 0 | decenter first |
| 12 | 0 | -167.562 | 13.825 | 0 | 0 | tilts first |
| 13 | 0 | 379.550 | -9.306 | 0 | 0 | decenter first |
| 15 | 0 | -379.550 | 9.306 | 0 | 0 | tilts first |
| 16 | 0 | 267.210 | -4.657 | 0 | 0 | decenter first |
| 18 | 0 | -267.210 | 4.657 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.5 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 8 | deg | 0.5 | printed | table 8, main beam angle in the reticle |
| len | distance between mask and wafer | along z | 2000 | mm | 1 | printed | table 8, overall length |

## Printed but not compared

- The error of the wavefront, the distortion and the coatings, where the patent gives them: see
  text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 9.9 um (rms) in the middle of the field, and within 24 um at its edges and corners. At the
  wafer that is 2.5 um and 6 um. The magnification comes out as 1/3.999 in x and 1/4.000 in y.
- The place of the field is not printed. It was found by tracing: the picture is sharp there, and
  gets worse quickly on both sides of it.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
