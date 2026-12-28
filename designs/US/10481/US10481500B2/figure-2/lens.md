# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.5, first design

- lens: US10481500B2/figure-2
- source: US10481500B2
- example: FIG. 2, tables 1 to 3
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
polynomials up to order 8, symmetric in x, and each is shifted and tilted. The last mirror has a
hole for the light, so the middle of the light cone is blocked. The fifth mirror has no hole, unlike
in most systems of this kind.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -2.685 of mirror 1
  is a tilt about x of +2.685 here, and so on.

## System

- Object at a distance of 815.666 from surface 1.
- Numerical aperture at the object 0.125.
- Fields, object height in mm as (x, y): (0, 115.72), (52, 115.72), (0, 111.72), (0, 119.72).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -7.68 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -1153.305 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -615.656 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 222.516 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 319.520 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 382.480 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -319.520 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 558.747 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1485.905 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 701.517 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -770.248 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 875.932 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 810.223 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -2.605966E+00 | -5.961575E-01 | 1.802738E+00 | -4.147176E-01 | 5.283440E+00 | -8.773495E-03 |
| x^2 y^0 | 9.076785E-06 | -2.333474E-03 | 9.771997E-05 | -1.351961E-04 | -3.072793E-04 | -3.218741E-05 |
| x^0 y^2 | -1.262804E-05 | -2.351151E-03 | -4.280681E-04 | -2.063652E-04 | -4.778011E-05 | -1.825268E-05 |
| x^2 y^1 | 5.547212E-08 | 1.113508E-06 | 1.714986E-06 | 4.601654E-08 | -7.454541E-07 | -3.779820E-09 |
| x^0 y^3 | 7.260181E-08 | 9.449646E-07 | 1.271140E-06 | 8.751761E-08 | -2.182587E-07 | 4.618324E-09 |
| x^4 y^0 | -2.717367E-10 | -5.643202E-09 | 1.100027E-10 | 2.753993E-11 | 1.011144E-10 | -1.051777E-11 |
| x^2 y^2 | -4.717758E-10 | -1.285056E-08 | -1.176444E-08 | -6.509076E-11 | -5.621785E-10 | -2.181974E-11 |
| x^0 y^4 | -1.535374E-10 | -5.716571E-09 | -8.317888E-09 | -1.255759E-10 | 1.083353E-10 | -7.220214E-12 |
| x^4 y^1 | 4.620639E-14 | 2.908858E-12 | -2.838235E-11 | -5.428510E-14 | -3.027549E-13 | 2.004008E-15 |
| x^2 y^3 | 1.354365E-13 | 2.499768E-12 | -4.853945E-11 | 1.768342E-14 | 3.032599E-12 | 4.901143E-15 |
| x^0 y^5 | 9.758474E-14 | -8.026135E-12 | -2.371972E-11 | 1.039111E-13 | 6.346065E-12 | 6.164413E-15 |
| x^6 y^0 | -1.650739E-19 | -1.746162E-14 | -4.622947E-14 | 4.561474E-17 | -1.475643E-15 | -4.982818E-18 |
| x^4 y^2 | 1.411917E-16 | -4.021338E-14 | -1.679149E-13 | 4.396111E-16 | -2.334912E-15 | -7.006257E-18 |
| x^2 y^4 | 4.293001E-16 | 3.421095E-14 | -2.624283E-13 | 4.785171E-16 | 2.028609E-14 | -2.259935E-18 |
| x^0 y^6 | 3.538529E-16 | 1.283163E-14 | 3.276365E-14 | 9.873439E-16 | 1.117653E-14 | 8.963014E-19 |
| x^6 y^1 | -2.078486E-19 | -1.183867E-16 | -3.132075E-16 | 2.806498E-19 | 1.669547E-17 | 3.910845E-21 |
| x^4 y^3 | -2.392439E-19 | -3.921710E-16 | -1.722114E-16 | 3.083030E-19 | 2.773189E-17 | 1.616941E-20 |
| x^2 y^5 | 3.774411E-19 | -4.353032E-16 | 4.633354E-16 | 1.078201E-18 | 2.004813E-17 | 1.540131E-20 |
| x^0 y^7 | -7.122980E-18 | -3.967812E-17 | 6.639885E-16 | -2.211631E-18 | -8.876500E-17 | 4.032079E-21 |
| x^8 y^0 | -1.403258E-22 | -5.276488E-20 | -1.503485E-18 | 1.126741E-22 | -3.102183E-20 | -3.780424E-24 |
| x^6 y^2 | -1.352342E-21 | 5.134116E-19 | -9.187180E-18 | -4.302896E-22 | 3.184593E-20 | -4.432214E-24 |
| x^4 y^4 | -2.843591E-21 | 8.052424E-19 | -1.538670E-17 | -9.478150E-22 | 1.108150E-20 | 1.149988E-24 |
| x^2 y^6 | 3.933427E-21 | 2.988855E-19 | -7.353139E-18 | -1.034931E-20 | -1.498632E-19 | 1.296327E-24 |
| x^0 y^8 | -1.881220E-20 | -5.733234E-19 | -1.441529E-18 | 2.416028E-21 | -4.165554E-19 | -1.440139E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.633 | 2.685 | 0 | 0 | decenter first |
| 3 | 0 | 4.633 | -2.685 | 0 | 0 | tilts first |
| 4 | 0 | -32.903 | 19.040 | 0 | 0 | decenter first |
| 6 | 0 | 32.903 | -19.040 | 0 | 0 | tilts first |
| 7 | 0 | -307.827 | 11.876 | 0 | 0 | decenter first |
| 9 | 0 | 307.827 | -11.876 | 0 | 0 | tilts first |
| 10 | 0 | -405.254 | -4.571 | 0 | 0 | decenter first |
| 12 | 0 | 405.254 | 4.571 | 0 | 0 | tilts first |
| 13 | 0 | -609.190 | 7.815 | 0 | 0 | decenter first |
| 15 | 0 | 609.190 | -7.815 | 0 | 0 | tilts first |
| 16 | 0 | -503.476 | 3.906 | 0 | 0 | decenter first |
| 18 | 0 | 503.476 | -3.906 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.5 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 8 | deg | 0.5 | printed | table 8, main beam angle in the reticle |
| len | distance between mask and wafer | along z | 1726 | mm | 1 | printed | table 8, overall length |

## Printed but not compared

- The error of the wavefront, the distortion and the coatings, where the patent gives them: see
  text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 2.2 um (rms) in the middle of the field, and within 4.6 um at its edges and corners. At the
  wafer that is 0.56 um and 1.2 um. The magnification comes out as 1/4.000 in x and 1/4.001 in y.
- The place of the field is not printed. It was found by tracing: the picture is sharp there, and
  gets worse quickly on both sides of it.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
