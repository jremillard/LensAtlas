# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x, NA 0.7, first design

- lens: US9541841B2/figure-2
- source: US9541841B2
- example: FIG. 2, tables 1 to 5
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
installation for microlithography including same". The mirrors are XY polynomials up to order 7,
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" 13.898 of mirror 1
  is a tilt about x of -13.898 here, and so on.

## System

- Object at a distance of 1200.000 from surface 1.
- Numerical aperture at the object 0.175.
- Fields, object height in mm as (x, y): (0, 184.11), (52, 184.11), (0, 180.11), (0, 188.11).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -11 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -2291.279 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -721.101 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -2003.251 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 721.324 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 2576.831 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -1000.223 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 2933.302 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1568.268 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 3515.962 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -368.266 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 1901.114 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 1025.084 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | 137.804 | 0 | mirror | mirror 7 |
| 21 | coordinate break |  | -456.818 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 516.359 | 0 | mirror | mirror 8 |
| 24 | coordinate break |  | 496.814 |  |  |
| 25 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 1.391729E+02 | 1.924891E+02 | 1.000000E+00 | 2.811102E+02 | 1.077461E+02 | 2.296772E+02 | 9.125522E+01 | 3.502938E+02 |
| x^2 y^0 | -2.583555E+00 | 0 | 1.447001E-04 | 5.575002E+00 | -2.092041E+00 | -8.263503E+00 | -1.682864E+01 | -4.040081E+00 |
| x^0 y^2 | -2.777209E+00 | 0 | 1.026582E-03 | 9.156611E+00 | -2.486951E+00 | -1.516445E+01 | -1.380463E+01 | -3.811332E+00 |
| x^2 y^1 | -5.651962E-02 | 0 | 2.744576E-06 | 2.336900E+00 | 1.429302E+00 | 5.785794E+00 | 2.047755E+00 | -4.693519E-01 |
| x^0 y^3 | -1.668574E-02 | 0 | 4.060185E-06 | 8.160836E-01 | -1.016992E-01 | -9.306398E+00 | 2.433397E-01 | -5.801486E-01 |
| x^4 y^0 | -2.033344E-02 | 0 | 9.803208E-10 | -2.278315E-02 | 5.647148E-03 | 4.536839E+00 | -1.442417E+00 | -4.424168E-01 |
| x^2 y^2 | -2.968910E-02 | 0 | 1.183307E-08 | -2.780811E-01 | 2.701739E-01 | 1.070774E+01 | -2.463768E+00 | -7.944757E-01 |
| x^0 y^4 | 9.759889E-04 | 0 | 2.640505E-08 | 1.479631E-01 | 5.150062E-02 | 2.286186E-01 | -1.025649E+00 | -4.497498E-01 |
| x^4 y^1 | -3.598485E-03 | 0 | 1.134972E-12 | 5.657643E-02 | 2.114215E-02 | -1.781246E+01 | 1.209715E-01 | -4.360223E-02 |
| x^2 y^3 | -9.046151E-04 | 0 | 6.247968E-11 | 9.226891E-02 | 4.867422E-03 | 1.163379E+01 | 5.563821E-01 | -1.074160E-01 |
| x^0 y^5 | 3.741070E-03 | 0 | 1.299612E-10 | -2.185467E-02 | -3.988814E-03 | 2.186139E+00 | 5.944520E-02 | -8.221248E-02 |
| x^6 y^0 | -2.103255E-04 | 0 | -7.216545E-16 | 9.054253E-04 | -1.973354E-03 | 1.605002E-01 | -2.528658E-01 | -9.499689E-02 |
| x^4 y^2 | -6.003027E-04 | 0 | 9.193934E-15 | 4.957745E-03 | -1.147834E-02 | 1.541706E+01 | -3.429063E-01 | -2.645639E-01 |
| x^2 y^4 | -1.978591E-04 | 0 | 1.622452E-13 | 8.222083E-03 | 1.714515E-02 | -1.764890E+01 | -1.428302E-01 | -2.260894E-01 |
| x^0 y^6 | 3.369030E-04 | 0 | 5.428281E-13 | 9.780579E-03 | 5.674116E-03 | 1.812547E+00 | 1.506507E-02 | -8.217212E-02 |
| x^6 y^1 | 0 | 0 | 0 | 0 | 0 | -2.901797E-01 | 3.419002E-01 | 3.739826E-02 |
| x^4 y^3 | 0 | 0 | 0 | 0 | 0 | -3.985797E+00 | 9.137173E-01 | 1.065627E-01 |
| x^2 y^5 | 0 | 0 | 0 | 0 | 0 | 5.369717E+00 | 8.108382E-01 | 9.148989E-02 |
| x^0 y^7 | 0 | 0 | 0 | 0 | 0 | -1.082760E+00 | 3.442016E-01 | 2.226480E-02 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 109.822 | -13.898 | 0 | 0 | decenter first |
| 3 | 0 | -109.822 | 13.898 | 0 | 0 | tilts first |
| 4 | 0 | -405.604 | -12.104 | 0 | 0 | decenter first |
| 6 | 0 | 405.604 | 12.104 | 0 | 0 | tilts first |
| 7 | 0 | -406.642 | -12.840 | 0 | 0 | decenter first |
| 9 | 0 | 406.642 | 12.840 | 0 | 0 | tilts first |
| 10 | 0 | -968.718 | -20.528 | 0 | 0 | decenter first |
| 12 | 0 | 968.718 | 20.528 | 0 | 0 | tilts first |
| 13 | 0 | -850.892 | 4.904 | 0 | 0 | decenter first |
| 15 | 0 | 850.892 | -4.904 | 0 | 0 | tilts first |
| 16 | 0 | -739.383 | 9.666 | 0 | 0 | decenter first |
| 18 | 0 | 739.383 | -9.666 | 0 | 0 | tilts first |
| 19 | 0 | -333.045 | -3.111 | 0 | 0 | decenter first |
| 21 | 0 | 333.045 | 3.111 | 0 | 0 | tilts first |
| 22 | 0 | -369.405 | 2.502 | 0 | 0 | decenter first |
| 24 | 0 | 369.405 | -2.502 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.7 |  | 0.004 | printed | text |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 18.0 | deg | 0.1 | printed | table 5, CRA center |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 12.9 | deg | 0.1 | printed | table 5, CRA center |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 14.9 | deg | 0.1 | printed | table 5, CRA center |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 8.4 | deg | 0.1 | printed | table 5, CRA center |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 16.0 | deg | 0.1 | printed | table 5, CRA center |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 14.0 | deg | 0.1 | printed | table 5, CRA center |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 0.9 | deg | 0.1 | printed | table 5, CRA center |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 4.9 | deg | 0.1 | printed | table 5, CRA center |

## Printed but not compared

- The greatest angle of incidence on each mirror, the distance between the last mirrors and the
  wafer, the wavefront: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 17 um (rms) in the middle of the field, and within 34 um at its edges and corners. At the
  wafer that is 4.3 um and 8.6 um. The magnification comes out as 1/4.006 in x and 1/3.991 in y.
- The place of the field is not printed. It was found by tracing: at this place all eight printed
  angles of incidence come out, to a tenth of a degree.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
