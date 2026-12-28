# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 8x, NA 0.5

- lens: US9298100B2/figure-10
- source: US9298100B2
- example: FIG. 10, tables 3 and 4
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
up to order 5, symmetric in x, and each is shifted and tilted. The last mirror has a hole for the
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -2.051 of mirror 1
  is a tilt about x of +2.051 here, and so on.

## System

- Object at a distance of 1023.157 from surface 1.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 81.93), (52, 81.93), (0, 77.93), (0, 85.93).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 6.09 deg.
- Stop: the patent puts it at mirror 3, surface 8. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -50610.892 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -686.714 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 1171.238 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 828.471 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 318.004 | 0 | mirror | mirror 3, stop here |
| 9 | coordinate break |  | -378.086 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 413.560 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 994.620 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 2997.146 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -612.464 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 817.300 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 654.356 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 4.156869E+03 | 4.620221E-02 | 9.990462E+00 | -9.081861E-03 | -2.372322E-01 | 6.789706E-03 |
| x^2 y^0 | 4.219939E-05 | -7.203705E-05 | -2.856541E-04 | -1.831594E-04 | -4.114605E-05 | 2.674563E-06 |
| x^0 y^2 | -2.952066E-04 | -8.835077E-05 | 1.576757E-04 | -1.812758E-04 | -3.733421E-05 | 7.346415E-06 |
| x^2 y^1 | -2.987815E-08 | 1.958263E-08 | 4.843132E-07 | -7.966262E-08 | -5.183892E-08 | -3.629397E-09 |
| x^0 y^3 | 5.768104E-07 | 8.430075E-08 | -7.326854E-08 | -9.457440E-08 | -2.814518E-08 | 9.209304E-11 |
| x^4 y^0 | 2.110770E-10 | 2.081353E-11 | 1.569949E-08 | -3.236129E-10 | 3.542926E-11 | 1.915378E-12 |
| x^2 y^2 | 3.100857E-10 | -1.622544E-11 | 3.080477E-08 | -6.357050E-10 | 8.409285E-11 | 4.860251E-12 |
| x^0 y^4 | -2.322578E-10 | -4.348550E-11 | -9.859142E-09 | -1.882466E-10 | -2.084652E-11 | 6.490959E-14 |
| x^4 y^1 | 0 | -7.908907E-15 | 0 | 1.810068E-13 | 1.675236E-13 | -2.002515E-15 |
| x^2 y^3 | 0 | 1.426458E-14 | 0 | -2.244745E-13 | 1.806451E-13 | -1.799322E-15 |
| x^0 y^5 | 0 | -1.321548E-14 | 0 | -2.730307E-13 | -1.337121E-14 | 3.920622E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -242.949 | 2.051 | 0 | 0 | decenter first |
| 3 | 0 | 242.949 | -2.051 | 0 | 0 | tilts first |
| 4 | 0 | -116.015 | -4.274 | 0 | 0 | decenter first |
| 6 | 0 | 116.015 | 4.274 | 0 | 0 | tilts first |
| 7 | 0 | 15.485 | 4.892 | 0 | 0 | decenter first |
| 9 | 0 | -15.485 | -4.892 | 0 | 0 | tilts first |
| 10 | 0 | -94.370 | -10.143 | 0 | 0 | decenter first |
| 12 | 0 | 94.370 | 10.143 | 0 | 0 | tilts first |
| 13 | 0 | 162.630 | 3.797 | 0 | 0 | decenter first |
| 15 | 0 | -162.630 | -3.797 | 0 | 0 | tilts first |
| 16 | 0 | -15.854 | 2.652 | 0 | 0 | decenter first |
| 18 | 0 | 15.854 | -2.652 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.5 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 134 | mm | 0.5 | printed | text |
| len | distance between mask and wafer | along z | 1823 | mm | 1 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 7.9 um (rms) in the middle of the field, and within 8.9 um at its edges and corners. At the
  wafer that is 0.99 um and 1.1 um. The magnification comes out as 1/8.000 in x and 1/8.001 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
