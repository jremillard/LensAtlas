# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x, NA 0.7, fourth design

- lens: US9541841B2/figure-6
- source: US9541841B2
- example: FIG. 6, tables 21 to 25
- type: lithography, mirrors
- elements: 8
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.7
- magnification: -0.25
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" 1.647 of mirror 1 is
  a tilt about x of -1.647 here, and so on.

## System

- Object at a distance of 1186.307 from surface 1.
- Numerical aperture at the object 0.175.
- Fields, object height in mm as (x, y): (0, 183.6), (52, 183.6), (0, 179.6), (0, 187.6).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -11.02 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -1057.067 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -996.274 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -171.65 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 800.000 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -3390.883 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -747.673 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 2967.537 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 810.338 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 901.556 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -838.004 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 1453.056 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 1525.307 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | 1342.674 | 0 | mirror | mirror 7 |
| 21 | coordinate break |  | -440.000 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 533.536 | 0 | mirror | mirror 8 |
| 24 | coordinate break |  | 500.000 |  |  |
| 25 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 3.112287E+02 | 5.000222E+01 | 1.777855E+02 | 2.427254E+02 | 3.512329E+02 | 3.023633E+02 | 1.426519E+02 | 3.609954E+02 |
| x^2 y^0 | 3.046566E+00 | 1.064196E+01 | -6.877734E+00 | -6.551249E+00 | -4.573647E+01 | -4.024996E+00 | 1.268827E+01 | -3.610149E+00 |
| x^0 y^2 | -9.345631E-01 | 9.287262E+00 | 8.387613E+00 | 1.519717E+01 | 6.570915E+01 | 3.505892E+00 | 2.487528E+01 | -3.384839E+00 |
| x^2 y^1 | 1.310350E+00 | 3.555893E-02 | 3.530965E+00 | -9.404541E-01 | 6.130253E+00 | 7.142856E-02 | 1.049660E+01 | -1.673243E+00 |
| x^0 y^3 | 1.263724E+00 | 4.292421E-02 | 6.688290E-01 | -4.943060E-01 | -8.254876E+00 | 1.505081E-01 | 4.493650E+00 | 3.862136E-01 |
| x^4 y^0 | 3.465670E-01 | 1.368611E-01 | 4.168167E-01 | 3.950788E-01 | -1.632324E+00 | -4.105825E-02 | 5.683165E-01 | -2.452075E-01 |
| x^2 y^2 | 3.686165E-01 | 2.826143E-01 | 4.548015E-01 | 8.139705E-01 | 2.581356E+01 | 3.828386E-01 | 9.603197E-01 | -8.621442E-01 |
| x^0 y^4 | -2.955880E-01 | 1.279130E-01 | 8.618199E-01 | 2.578137E-01 | 1.142839E+01 | 2.995281E-01 | 3.063827E+00 | -2.565034E-01 |
| x^4 y^1 | 1.388350E-01 | -2.062190E-03 | -1.023555E-01 | -2.173318E-02 | 8.106282E+00 | 1.409606E-02 | 1.040280E+00 | -1.604729E-01 |
| x^2 y^3 | 6.394936E-01 | -1.020434E-02 | 4.243009E-01 | -1.962551E-01 | -2.483329E+01 | 1.782779E-02 | 2.799100E+00 | -2.378679E-01 |
| x^0 y^5 | 7.905554E-01 | -1.557739E-02 | -9.255935E-02 | -3.405651E-02 | 2.694276E+02 | 1.939092E-01 | -1.824900E+00 | -4.574219E-02 |
| x^6 y^0 | 2.617373E-02 | 7.844020E-03 | 3.081821E-02 | -6.861022E-03 | -6.100639E-01 | -5.175487E-03 | -7.523206E-02 | -9.805794E-03 |
| x^4 y^2 | 1.959395E-02 | 2.415746E-02 | 2.964292E-01 | 1.528241E-01 | -2.248702E+00 | 1.108354E-02 | 1.859196E+00 | -3.526866E-02 |
| x^2 y^4 | 1.720147E-02 | 4.531030E-02 | 3.540745E-01 | 2.274938E-01 | 8.222398E+01 | -2.403335E-01 | 7.394908E-01 | -1.767572E-01 |
| x^0 y^6 | -6.633964E-02 | 2.972322E-02 | 5.257411E-01 | -1.542362E-02 | -3.356155E+02 | -4.605330E-01 | -2.700135E+00 | 7.962477E-03 |
| x^6 y^1 | -5.472350E-03 | 4.354398E-04 | 0 | -2.594216E-02 | 0 | 5.400970E-04 | 1.168550E-01 | -7.737162E-02 |
| x^4 y^3 | -2.651224E-02 | 3.994861E-04 | 0 | -5.201138E-02 | 0 | 3.095018E-02 | -7.480038E-02 | -1.136501E-01 |
| x^2 y^5 | -1.191772E-01 | -6.180427E-03 | 0 | -2.787381E-02 | 0 | 1.964907E-01 | -1.557412E+00 | -1.040260E-01 |
| x^0 y^7 | -1.524798E-01 | -6.434917E-03 | 0 | -3.797224E-04 | 0 | 2.329587E-01 | 1.305815E+00 | 2.160015E-02 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -46.600 | -1.647 | 0 | 0 | decenter first |
| 3 | 0 | 46.600 | 1.647 | 0 | 0 | tilts first |
| 4 | 0 | -300.441 | -1.329 | 0 | 0 | decenter first |
| 6 | 0 | 300.441 | 1.329 | 0 | 0 | tilts first |
| 7 | 0 | -465.188 | -1.354 | 0 | 0 | decenter first |
| 9 | 0 | 465.188 | 1.354 | 0 | 0 | tilts first |
| 10 | 0 | -656.402 | -6.060 | 0 | 0 | decenter first |
| 12 | 0 | 656.402 | 6.060 | 0 | 0 | tilts first |
| 13 | 0 | -687.900 | -10.774 | 0 | 0 | decenter first |
| 15 | 0 | 687.900 | 10.774 | 0 | 0 | tilts first |
| 16 | 0 | -1057.048 | -19.041 | 0 | 0 | decenter first |
| 18 | 0 | 1057.048 | 19.041 | 0 | 0 | tilts first |
| 19 | 0 | -667.984 | -14.303 | 0 | 0 | decenter first |
| 21 | 0 | 667.984 | 14.303 | 0 | 0 | tilts first |
| 22 | 0 | -707.697 | 0.319 | 0 | 0 | decenter first |
| 24 | 0 | 707.697 | -0.319 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | -0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.7 |  | 0.004 | printed | text |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 12.6 | deg | 0.1 | printed | table 25, CRA center |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 13.0 | deg | 0.1 | printed | table 25, CRA center |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 13.0 | deg | 0.1 | printed | table 25, CRA center |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 8.3 | deg | 0.1 | printed | table 25, CRA center |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 13.0 | deg | 0.1 | printed | table 25, CRA center |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 4.7 | deg | 0.1 | printed | table 25, CRA center |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 0.0 | deg | 0.1 | printed | table 25, CRA center |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 7.2 | deg | 0.1 | printed | table 25, CRA center |

## Printed but not compared

- The greatest angle of incidence on each mirror, the distance between the last mirrors and the
  wafer, the wavefront: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 14 um (rms) in the middle of the field, and within 20 um at its edges and corners. At the
  wafer that is 3.5 um and 5 um. The magnification comes out as 1/4.000 in x and 1/3.999 in y.
- The place of the field is not printed. It was found by tracing: at this place all eight printed
  angles of incidence come out, to a tenth of a degree.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- The picture is upside down: it has the opposite direction of the mask in x and in y.
