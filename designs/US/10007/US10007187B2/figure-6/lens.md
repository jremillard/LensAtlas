# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x smaller in x, 8x smaller in y, NA 0.5

- lens: US10007187B2/figure-6
- source: US10007187B2
- example: FIG. 6 and 7, tables 9 to 12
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -4.070 of mirror 6
  is a tilt about x of +4.070 here, and so on.

## System

- Object at a distance of 752.663 from surface 1. The object of this table is the wafer.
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
| 2 | XY polynomial | -770.716 | 0 | mirror | mirror 6 |
| 3 | coordinate break |  | -702.663 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -150.912 | 0 | mirror | mirror 5 |
| 6 | coordinate break |  | 1382.613 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -996.191 | 0 | mirror | mirror 4 |
| 9 | coordinate break |  | -579.950 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -3722.693 | 0 | mirror | mirror 3 |
| 12 | coordinate break |  | 805.250 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | -19143.068 | 0 | mirror | mirror 2 |
| 15 | coordinate break |  | -805.250 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 1526.626 | 0 | mirror | mirror 1 |
| 18 | coordinate break |  | 1011.848 |  |  |
| 19 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 2.899772E+02 | 6.300046E+01 | 2.064580E+02 | 8.132829E+01 | 7.472082E+01 | 1.311311E+02 |
| x^2 y^0 | 1.014388E+00 | 5.967807E+00 | 1.640439E+00 | -3.018727E+00 | -4.089101E-01 | -1.333076E-01 |
| x^0 y^2 | 9.176806E-01 | 5.297172E+00 | 1.185698E+01 | 2.571222E+00 | 3.746969E+00 | 8.408741E-01 |
| x^2 y^1 | 2.666213E-02 | -2.932506E-02 | -5.795084E-01 | -2.111739E-01 | -1.877269E-01 | 3.355099E-02 |
| x^0 y^3 | 1.276213E-02 | -1.747940E-01 | 2.665088E-01 | -1.035192E-03 | -1.810657E-01 | -3.518765E-03 |
| x^4 y^0 | 3.194237E-02 | 1.741906E-01 | 4.142971E-02 | -9.587021E-05 | -1.882449E-03 | 2.861048E-03 |
| x^2 y^2 | 5.891573E-02 | 4.136465E-01 | -2.431409E-02 | -2.154549E-02 | 8.492037E-02 | 3.127905E-02 |
| x^0 y^4 | 2.892148E-02 | 1.408837E-01 | 8.604418E-01 | 1.331548E-02 | -4.386749E-01 | 7.200871E-03 |
| x^4 y^1 | 5.053354E-04 | 8.947414E-03 | 1.339774E-03 | 3.718201E-03 | -6.344503E-03 | -2.655046E-04 |
| x^2 y^3 | 3.013407E-03 | 4.414092E-02 | -2.210148E-02 | 4.305507E-03 | -1.265202E-01 | -6.358900E-03 |
| x^0 y^5 | 2.088577E-03 | 3.281648E-02 | -1.242199E+00 | -5.587835E-03 | -6.311675E-01 | -1.276179E-02 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -11.861 | 4.070 | 0 | 0 | decenter first |
| 3 | 0 | 11.861 | -4.070 | 0 | 0 | tilts first |
| 4 | 0 | 78.940 | 6.401 | 0 | 0 | decenter first |
| 6 | 0 | -78.940 | -6.401 | 0 | 0 | tilts first |
| 7 | 0 | -76.134 | 16.914 | 0 | 0 | decenter first |
| 9 | 0 | 76.134 | -16.914 | 0 | 0 | tilts first |
| 10 | 0 | 224.849 | 20.375 | 0 | 0 | decenter first |
| 12 | 0 | -224.849 | -20.375 | 0 | 0 | tilts first |
| 13 | 0 | 34.161 | 18.683 | 0 | 0 | decenter first |
| 15 | 0 | -34.161 | -18.683 | 0 | 0 | tilts first |
| 16 | 0 | 393.420 | 9.044 | 0 | 0 | decenter first |
| 18 | 0 | -393.420 | -9.044 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 4 |  | 0.02 | printed | text |
| my | magnification | y | 8 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask | x | 0.125 |  | 0.001 | printed | calculated from the printed values at the wafer |
| len | distance between mask and wafer | along z | 1865 | mm | 1 | printed | text, optical overall length |

## Printed but not compared

- The wavefront, where the patent gives it: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 8.7 um (rms) in the middle of the field, and within 16 um at its edges and corners. At the
  wafer that is 2.2 um and 4 um. The magnification comes out as 1/4.000 in x and 1/8.002 in y.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
