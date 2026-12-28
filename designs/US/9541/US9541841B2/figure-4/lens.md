# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x, NA 0.7, second design

- lens: US9541841B2/figure-4
- source: US9541841B2
- example: FIG. 4, tables 11 to 15
- type: lithography, mirrors
- elements: 8
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.7
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Eight freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system and projection exposure
installation for microlithography including same". The mirrors are XY polynomials up to order 10,
symmetric in x, and each is shifted and tilted. The last mirror has a hole for the light, so the
middle of the light cone is blocked. The patent prints the angle at which the middle ray meets each
mirror, which tests every mirror one by one.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j, with
  x and y divided by the normalization radius r_norm first. The patent prints X2Y3 for x^2 y^3.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -1.429 of mirror 1
  is a tilt about x of +1.429 here, and so on.

## System

- Object at a distance of 1200.000 from surface 1.
- Numerical aperture at the object 0.175.
- Fields, object height in mm as (x, y): (0, 183.81), (52, 183.81), (0, 179.81), (0, 187.81).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -11.01 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -2785.004 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -1000.000 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -2418.926 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 816.491 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -6714.751 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -816.491 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 3738.096 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 816.491 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 6656.352 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -344.683 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 1997.465 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 961.693 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | 281.984 | 0 | mirror | mirror 7 |
| 21 | coordinate break |  | -417.010 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 535.512 | 0 | mirror | mirror 8 |
| 24 | coordinate break |  | 477.010 |  |  |
| 25 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 1.391729E+02 | 1.924891E+02 | 1.901909E+02 | 2.811102E+02 | 1.077461E+02 | 1.822330E+02 | 9.125522E+01 | 3.502938E+02 |
| x^2 y^0 | -3.039889E+00 | -1.950939E+01 | -3.664497E+00 | 1.632668E+00 | -6.306644E-01 | -8.131057E-01 | -1.008697E+01 | -6.576175E+00 |
| x^0 y^2 | -1.114010E+00 | 1.169277E+01 | 1.587920E+01 | 8.263651E+00 | -1.784965E+00 | -4.349640E+00 | -5.126869E+00 | -4.967218E+00 |
| x^2 y^1 | 1.915678E-02 | 6.895278E-01 | 3.623781E+00 | 3.933141E+00 | 6.853141E-01 | 2.644947E+00 | 4.756397E-01 | -2.820238E+00 |
| x^0 y^3 | -3.093050E-03 | 2.830726E-01 | -7.431903E-01 | -4.188199E+00 | -7.208295E-01 | -2.482997E+00 | -7.092681E-01 | -1.471917E+00 |
| x^4 y^0 | -1.641088E-02 | -6.074689E+00 | 1.810760E-01 | 2.007144E-01 | 1.830156E-02 | 2.077881E-02 | -2.376353E-01 | -6.582380E-01 |
| x^2 y^2 | -3.623319E-02 | -4.594613E+00 | -9.264661E-01 | 3.046651E-01 | -5.069118E-03 | -8.335894E-02 | -1.085335E+00 | -2.669898E+00 |
| x^0 y^4 | -2.754708E-02 | -4.698222E-01 | -5.821947E+00 | -1.186374E+00 | 4.216116E-02 | -8.022227E-01 | -1.615067E-01 | -1.063132E+00 |
| x^4 y^1 | 6.571108E-05 | 1.476163E-01 | 4.530214E-02 | 3.070826E-02 | 3.258732E-03 | 1.172971E-03 | -4.077595E-02 | -6.629103E-01 |
| x^2 y^3 | -4.650318E-04 | -3.438712E-01 | -3.286636E-02 | 1.347656E-01 | -3.353511E-03 | -1.306658E-01 | 2.038882E-01 | -1.163807E+00 |
| x^0 y^5 | -1.854428E-03 | -2.694562E-02 | 1.751086E+00 | -5.391557E-01 | -7.284514E-03 | -4.437906E-01 | 3.950093E-03 | -3.484713E-01 |
| x^6 y^0 | -9.773129E-05 | -2.281022E+00 | -1.419240E-03 | -1.312553E-02 | -2.377877E-04 | -6.041670E-03 | -1.754535E-02 | -1.288779E-01 |
| x^4 y^2 | -1.858423E-04 | -1.298678E+00 | 2.817316E-03 | 1.089120E-02 | 2.190687E-04 | 2.714305E-02 | -1.401903E-02 | -5.882216E-01 |
| x^2 y^4 | -1.012804E-04 | -4.227494E-01 | -3.618355E-01 | 1.094884E-03 | 1.401386E-03 | -2.861737E-01 | -5.472869E-02 | -5.266178E-01 |
| x^0 y^6 | -1.262466E-03 | -1.054395E-01 | -3.743455E-01 | -2.858180E-01 | -1.574994E-03 | 1.075999E+00 | -5.312186E-02 | -2.020603E-01 |
| x^6 y^1 | 6.921277E-06 | -3.758474E-02 | -5.241247E-03 | -1.790594E-02 | -3.002545E-04 | -1.358117E-02 | 3.333989E-03 | -1.309341E-01 |
| x^4 y^3 | 3.517879E-05 | 4.326099E-02 | -2.018686E-02 | -9.242751E-04 | -6.760292E-05 | 1.068399E-01 | -1.044041E-02 | -2.637617E-01 |
| x^2 y^5 | 5.892271E-05 | -9.508278E-03 | -1.189753E-01 | 1.458429E-01 | 6.561671E-04 | 1.304566E+00 | -3.122682E-02 | -7.503038E-02 |
| x^0 y^7 | 3.417870E-06 | -5.247070E-03 | -7.357065E-01 | 5.753960E-02 | 1.212678E-02 | -3.987953E+00 | 1.736946E-02 | -7.223693E-02 |
| x^8 y^0 | -9.554218E-07 | -7.272963E-01 | -6.772300E-04 | 9.100343E-04 | 2.315727E-06 | 1.565750E-03 | -9.944687E-04 | -3.033169E-02 |
| x^6 y^2 | -4.878138E-06 | -6.858926E-01 | -3.537353E-03 | 2.284795E-02 | 1.764119E-04 | -2.097238E-02 | -5.850469E-03 | -1.360298E-01 |
| x^4 y^4 | -1.246777E-05 | -2.311884E-01 | -6.041326E-02 | -2.363455E-02 | 4.854455E-04 | -2.418424E-02 | -5.126173E-03 | -6.092184E-02 |
| x^2 y^6 | 2.520699E-05 | -9.260169E-02 | 1.028803E-01 | -1.438147E-01 | -3.060385E-03 | -4.574111E+00 | 1.777025E-02 | 2.762866E-02 |
| x^0 y^8 | 9.372045E-05 | -1.066905E-02 | 3.019114E-01 | -1.225941E-02 | -1.736742E-02 | 9.356781E+00 | 9.192638E-04 | -5.172238E-02 |
| x^8 y^1 | -1.473843E-07 | 9.030753E-02 | -1.674129E-04 | -2.618253E-04 | -4.968109E-06 | 5.034875E-03 | 1.321681E-05 | -3.921662E-02 |
| x^6 y^3 | 2.240777E-08 | 1.711192E-02 | -2.775699E-03 | -1.272334E-02 | -2.587473E-04 | 7.691805E-03 | 1.782803E-03 | -8.902717E-02 |
| x^4 y^5 | -5.073376E-06 | -8.092571E-02 | -4.574580E-02 | 5.141071E-02 | 1.161995E-04 | 3.770025E-02 | 4.104413E-03 | 3.316059E-02 |
| x^2 y^7 | 1.126895E-06 | -1.514470E-02 | -3.716869E-01 | -1.593324E-01 | 1.086487E-03 | 7.720410E+00 | -4.353102E-03 | 4.891373E-02 |
| x^0 y^9 | -6.854409E-07 | -5.553399E-03 | -2.665498E-02 | 2.686679E-02 | 1.232430E-02 | -1.592960E+01 | -4.166954E-03 | -2.555542E-02 |
| x^10 y^0 | 8.360519E-09 | -8.995632E-01 | -4.098349E-05 | -3.669565E-04 | -1.216343E-06 | -8.778750E-04 | -1.361528E-04 | -1.044028E-02 |
| x^8 y^2 | -5.784758E-09 | -1.209616E+00 | 9.603474E-05 | 1.880039E-03 | 1.880606E-05 | 3.190780E-03 | -7.336917E-04 | -3.156938E-02 |
| x^6 y^4 | 4.556422E-07 | -5.228899E-01 | -1.480464E-02 | 2.134632E-03 | 1.312239E-04 | 9.102337E-03 | -2.273357E-03 | -2.912910E-02 |
| x^4 y^6 | 3.491760E-07 | -1.140616E-01 | -1.424913E-01 | 3.991324E-02 | -8.938566E-05 | 1.546002E-01 | -3.259798E-03 | 2.214124E-02 |
| x^2 y^8 | -2.045191E-06 | -4.320081E-03 | -5.676012E-01 | -1.509924E-02 | 7.867206E-05 | -5.454932E+00 | -1.021359E-03 | 1.158631E-02 |
| x^0 y^10 | -5.027034E-06 | -4.503141E-03 | -1.036345E+00 | 3.105986E-01 | -3.507499E-03 | 1.289602E+01 | 8.306512E-04 | -1.011702E-02 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -49.248 | 1.429 | 0 | 0 | decenter first |
| 3 | 0 | 49.248 | -1.429 | 0 | 0 | tilts first |
| 4 | 0 | -192.310 | 2.805 | 0 | 0 | decenter first |
| 6 | 0 | 192.310 | -2.805 | 0 | 0 | tilts first |
| 7 | 0 | -392.117 | -6.936 | 0 | 0 | decenter first |
| 9 | 0 | 392.117 | 6.936 | 0 | 0 | tilts first |
| 10 | 0 | -819.357 | -11.898 | 0 | 0 | decenter first |
| 12 | 0 | 819.357 | 11.898 | 0 | 0 | tilts first |
| 13 | 0 | -874.004 | 11.077 | 0 | 0 | decenter first |
| 15 | 0 | 874.004 | -11.077 | 0 | 0 | tilts first |
| 16 | 0 | -759.826 | 2.432 | 0 | 0 | decenter first |
| 18 | 0 | 759.826 | -2.432 | 0 | 0 | tilts first |
| 19 | 0 | -529.540 | -14.294 | 0 | 0 | decenter first |
| 21 | 0 | 529.540 | 14.294 | 0 | 0 | tilts first |
| 22 | 0 | -461.260 | 11.469 | 0 | 0 | decenter first |
| 24 | 0 | 461.260 | -11.469 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.7 |  | 0.004 | printed | text |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 9.6 | deg | 0.1 | printed | table 15, CRA center |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 10.9 | deg | 0.1 | printed | table 15, CRA center |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 20.7 | deg | 0.1 | printed | table 15, CRA center |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 15.7 | deg | 0.1 | printed | table 15, CRA center |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 7.3 | deg | 0.1 | printed | table 15, CRA center |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 15.9 | deg | 0.1 | printed | table 15, CRA center |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 0.8 | deg | 0.1 | printed | table 15, CRA center |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 7.6 | deg | 0.1 | printed | table 15, CRA center |

## Printed but not compared

- The greatest angle of incidence on each mirror, the distance between the last mirrors and the
  wafer, the wavefront: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 12 um (rms) in the middle of the field, and within 12 um at its edges and corners. At the
  wafer that is 2.9 um and 3 um. The magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field is not printed. It was found by tracing: at this place all eight printed
  angles of incidence come out, to a tenth of a degree.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
