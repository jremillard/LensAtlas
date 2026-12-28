# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x smaller in x, 8x smaller in y, NA 0.5

- lens: US10007187B2/figure-2
- source: US10007187B2
- example: FIG. 2 and 3, tables 1 to 4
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
system". The mirrors are XY polynomials up to order 7, symmetric in x, and each is shifted and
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" 0.323 of mirror 6 is
  a tilt about x of -0.323 here, and so on.

## System

- Object at a distance of 852.884 from surface 1. The object of this table is the wafer.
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
| 2 | XY polynomial | -889.919 | 0 | mirror | mirror 6 |
| 3 | coordinate break |  | -802.884 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -219.761 | 0 | mirror | mirror 5 |
| 6 | coordinate break |  | 1800.787 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -999.946 | 0 | mirror | mirror 4 |
| 9 | coordinate break |  | -434.619 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -1033.356 | 0 | mirror | mirror 3 |
| 12 | coordinate break |  | 483.832 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 2464.083 | 0 | mirror | mirror 2 |
| 15 | coordinate break |  | -947.116 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 1323.688 | 0 | mirror | mirror 1 |
| 18 | coordinate break |  | 1047.116 |  |  |
| 19 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 3.303831E-03 | 2.041437E-02 | -1.056546E-01 | 5.744686E-01 | -3.325393E+02 | -1.583030E-02 |
| r_norm | 2.899772E+02 | 6.300046E+01 | 2.064580E+02 | 8.132829E+01 | 7.472082E+01 | 1.311311E+02 |
| x^2 y^0 | 1.106645E+00 | 4.620513E+00 | 1.065419E+00 | 3.551408E-01 | 3.277030E-01 | -2.811984E-02 |
| x^0 y^2 | 1.316656E+00 | 4.632819E+00 | 2.089523E+00 | 2.123536E+00 | 1.609563E+00 | -4.135835E-01 |
| x^2 y^1 | -6.987016E-02 | 6.244905E-02 | 2.322141E-01 | 2.013521E-01 | -6.948142E-01 | -3.866470E-02 |
| x^0 y^3 | -1.544816E-01 | -2.303227E-01 | -2.158981E-01 | -1.210907E-02 | 3.694447E-01 | -1.853273E-02 |
| x^4 y^0 | 3.297744E-02 | 9.371547E-02 | 7.579352E-02 | 5.478320E-02 | 1.369729E-01 | 1.349339E-03 |
| x^2 y^2 | 6.476911E-02 | 1.671737E-01 | 8.744751E-02 | 7.482002E-02 | 1.984843E-01 | 3.032808E-03 |
| x^0 y^4 | 5.431530E-02 | 7.743085E-02 | 2.360575E-01 | 8.327949E-02 | -1.227576E-01 | -2.824781E-03 |
| x^4 y^1 | -7.040479E-04 | 4.607809E-03 | 3.961681E-03 | -2.048831E-03 | -4.568931E-02 | -4.300195E-04 |
| x^2 y^3 | -6.159827E-03 | -1.034287E-02 | 9.782459E-03 | -4.029059E-03 | -1.713508E-02 | -6.501645E-04 |
| x^0 y^5 | -4.061987E-03 | -3.840440E-03 | -1.297054E-01 | -1.415756E-02 | 6.185385E-03 | 3.144628E-03 |
| x^6 y^0 | 1.398226E-03 | 3.085471E-03 | 6.847894E-03 | 1.998416E-04 | -1.834856E-02 | 6.906841E-05 |
| x^4 y^2 | 2.977799E-03 | 8.906352E-03 | 6.372742E-03 | -1.979383E-03 | -3.309794E-02 | 5.274081E-05 |
| x^2 y^4 | 4.433992E-03 | 8.678073E-03 | -2.569810E-02 | -5.943296E-03 | -5.169942E-02 | -1.330272E-03 |
| x^0 y^6 | 1.255594E-03 | 1.683572E-03 | 9.106731E-02 | 1.246118E-03 | -1.603819E-01 | -1.363317E-02 |
| x^6 y^1 | 2.969767E-04 | 1.881484E-04 | 1.342374E-03 | 1.584327E-04 | 7.876367E-03 | -2.377257E-05 |
| x^4 y^3 | -2.820109E-04 | -1.123168E-03 | -5.896992E-03 | -3.187207E-04 | -1.244804E-02 | -2.251271E-04 |
| x^2 y^5 | -3.654895E-04 | -5.949903E-04 | 1.660704E-03 | -5.566691E-04 | -5.746055E-02 | -9.996573E-04 |
| x^0 y^7 | 8.966891E-05 | -3.952323E-04 | -3.764049E-02 | -1.399787E-03 | -3.870909E-02 | 4.001012E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -51.252 | -0.323 | 0 | 0 | decenter first |
| 3 | 0 | 51.252 | 0.323 | 0 | 0 | tilts first |
| 4 | 0 | -99.408 | -7.067 | 0 | 0 | decenter first |
| 6 | 0 | 99.408 | 7.067 | 0 | 0 | tilts first |
| 7 | 0 | 123.654 | 2.444 | 0 | 0 | decenter first |
| 9 | 0 | -123.654 | -2.444 | 0 | 0 | tilts first |
| 10 | 0 | 215.631 | -10.483 | 0 | 0 | decenter first |
| 12 | 0 | -215.631 | 10.483 | 0 | 0 | tilts first |
| 13 | 0 | 528.818 | -16.940 | 0 | 0 | decenter first |
| 15 | 0 | -528.818 | 16.940 | 0 | 0 | tilts first |
| 16 | 0 | 512.855 | -3.488 | 0 | 0 | decenter first |
| 18 | 0 | -512.855 | 3.488 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 4 |  | 0.02 | printed | text |
| my | magnification | y | 8 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask | x | 0.125 |  | 0.001 | printed | calculated from the printed values at the wafer |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.5 | printed | text |
| len | distance between mask and wafer | along z | 2000 | mm | 1 | printed | text, optical overall length |

## Printed but not compared

- The wavefront, where the patent gives it: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 4.1 um (rms) in the middle of the field, and within 4.5 um at its edges and corners. At the
  wafer that is 1 um and 1.1 um. The magnification comes out as 1/4.000 in x and 1/8.000 in y.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
