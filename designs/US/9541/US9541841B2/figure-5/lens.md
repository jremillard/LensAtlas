# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x, NA 0.7, third design

- lens: US9541841B2/figure-5
- source: US9541841B2
- example: FIG. 5, tables 16 to 20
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" 2.264 of mirror 1 is
  a tilt about x of -2.264 here, and so on.

## System

- Object at a distance of 1161.966 from surface 1.
- Numerical aperture at the object 0.175.
- Fields, object height in mm as (x, y): (0, 183.9), (52, 183.9), (0, 179.9), (0, 187.9).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -11.01 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -31263.637 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -949.126 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -726.664 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 947.952 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 24108.976 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -699.574 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 919.903 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 642.598 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 266.364 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -733.610 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 1455.611 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 1369.794 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | -2010.96 | 0 | mirror | mirror 7 |
| 21 | coordinate break |  | -376.278 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 451.922 | 0 | mirror | mirror 8 |
| 24 | coordinate break |  | 436.278 |  |  |
| 25 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 3.194791E+02 | 1.167936E+02 | 3.931871E+02 | 3.991943E+02 | 1.232068E+02 | 3.329839E+02 | 8.354899E+01 | 3.136686E+02 |
| x^2 y^0 | -3.258372E+01 | -1.219798E-01 | -2.953079E+01 | -4.168140E+01 | -6.985888E+00 | 9.849253E+00 | 1.067347E+01 | -4.281964E+00 |
| x^0 y^2 | -1.526516E+01 | 1.176362E+01 | 6.612228E+01 | -2.810949E+01 | -1.365591E+01 | 7.592142E+00 | 1.555716E+01 | -3.334926E+00 |
| x^2 y^1 | 1.312302E+00 | 5.191625E-01 | 8.698489E-01 | -8.859573E+00 | -2.953383E+00 | -8.839306E-01 | 3.095145E-01 | -1.718961E+00 |
| x^0 y^3 | 1.493382E+00 | 7.693872E-02 | 1.628570E+00 | -7.802472E+00 | -2.451249E+00 | -8.332959E-01 | 7.559278E-01 | -2.469636E-01 |
| x^4 y^0 | -5.489775E-01 | -4.557557E-01 | -8.536037E-01 | -4.861520E+00 | -1.145126E+00 | 4.596967E-01 | 3.820446E-01 | -5.171758E-01 |
| x^2 y^2 | -9.990567E-01 | -4.598052E-02 | 4.700149E+00 | -6.969518E+00 | -2.249606E+00 | 6.878113E-01 | 9.843236E-01 | -7.924602E-01 |
| x^0 y^4 | 1.535396E-01 | 5.205893E-02 | 2.500124E+01 | -1.759428E+00 | -8.401452E-01 | 2.795789E-01 | 2.049731E-01 | -4.717540E-01 |
| x^4 y^1 | 1.733835E-02 | 6.616423E-02 | -1.926779E+00 | -4.073684E-01 | -1.406897E-01 | -5.028602E-02 | 8.745504E-02 | -1.802765E-01 |
| x^2 y^3 | -9.790169E-02 | 1.245728E-02 | -1.428010E+00 | -1.694100E+00 | -6.903152E-01 | -2.017370E-01 | 7.365305E-02 | -6.206105E-01 |
| x^0 y^5 | 1.355137E-01 | 1.874823E-03 | 2.869180E+01 | -9.927794E-01 | -4.750560E-01 | -8.520163E-02 | 1.496849E-01 | -1.110232E-01 |
| x^6 y^0 | -1.759855E-02 | -5.100225E-02 | -9.240588E-02 | -4.411115E-01 | -1.592384E-01 | 2.532391E-02 | 3.765248E-02 | -1.388330E-01 |
| x^4 y^2 | -4.552339E-02 | -2.224730E-02 | -4.959436E-01 | -6.405673E-01 | -2.406270E-01 | 9.128300E-02 | 8.660659E-02 | -3.031028E-01 |
| x^2 y^4 | -2.819621E-02 | 5.344684E-04 | 3.988065E+00 | 1.739222E-01 | 1.602681E-01 | 3.045698E-01 | 5.780761E-02 | -2.989862E-01 |
| x^0 y^6 | 6.902903E-02 | 8.325394E-04 | 2.627178E+00 | -6.339041E-01 | -1.658128E-02 | -3.970140E-01 | 4.455236E-02 | -8.689672E-02 |
| x^6 y^1 | 3.372852E-03 | 1.135036E-02 | 4.066538E-01 | 1.674889E-01 | 1.752822E-03 | -1.939764E-03 | 1.768614E-02 | -1.614767E-02 |
| x^4 y^3 | 1.250821E-02 | 3.595730E-03 | -3.103456E+00 | 5.382307E-01 | -2.231439E-01 | -1.227430E-01 | 2.126818E-02 | -1.526322E-01 |
| x^2 y^5 | 3.992684E-02 | 3.124811E-04 | -5.631099E+00 | 6.692196E-01 | -3.131178E-01 | -7.635510E-01 | 6.478870E-02 | -1.767268E-01 |
| x^0 y^7 | 2.315183E-01 | 1.299816E-04 | 6.949971E+01 | 5.475693E-02 | -9.688856E-02 | 7.594021E-01 | 1.515328E-02 | -2.537528E-02 |
| x^8 y^0 | -1.732701E-03 | -8.337796E-03 | 7.642953E-02 | -6.928293E-03 | -1.479787E-02 | 3.156230E-03 | 2.539496E-03 | -3.125581E-02 |
| x^6 y^2 | -3.401082E-03 | -4.933462E-03 | 1.278219E-01 | 1.388569E-01 | -1.970321E-02 | 4.227980E-02 | 3.498066E-03 | -1.298464E-01 |
| x^4 y^4 | -7.053083E-03 | -4.792916E-04 | 7.521857E+00 | 6.597841E-01 | 4.048260E-02 | 3.626897E-01 | 3.280708E-02 | -1.552541E-01 |
| x^2 y^6 | 1.767130E-03 | -2.296162E-05 | 1.343779E+01 | 5.139437E-02 | -1.565422E-01 | 1.179739E+00 | 3.181044E-02 | -9.841456E-02 |
| x^0 y^8 | 2.737297E-02 | -1.766605E-05 | -6.772541E+01 | 2.284595E-01 | 1.454525E-01 | -9.601880E-01 | 9.707115E-03 | -2.214437E-02 |
| x^8 y^1 | -8.690654E-04 | 3.092517E-03 | 2.293432E-01 | 1.148039E-01 | 3.675066E-03 | -5.423406E-03 | -4.020635E-03 | -9.534923E-03 |
| x^6 y^3 | -5.787668E-04 | 1.157535E-03 | 4.294868E+00 | 4.846608E-01 | -7.149047E-02 | -1.156255E-01 | -9.463449E-03 | -6.040634E-02 |
| x^4 y^5 | -5.705029E-03 | 8.073174E-05 | 1.552612E+01 | 1.120436E+00 | 7.572720E-02 | -4.505891E-01 | 7.021303E-03 | -1.025763E-01 |
| x^2 y^7 | -3.612100E-02 | 3.950700E-05 | 4.967685E+01 | 4.074027E-01 | 1.708312E-01 | -1.066607E+00 | 1.154201E-03 | -5.962207E-02 |
| x^0 y^9 | -7.157253E-02 | 2.715147E-06 | 1.954721E+02 | -4.317552E-01 | -8.136007E-02 | 1.240254E+00 | -6.239957E-03 | -5.045564E-03 |
| x^10 y^0 | 6.133315E-04 | -2.627836E-04 | -5.113949E-03 | -3.292934E-03 | -7.845712E-03 | -2.763743E-04 | 3.528049E-03 | -1.447104E-02 |
| x^8 y^2 | 9.029311E-04 | -6.151560E-04 | 3.816816E-01 | 7.049261E-02 | -1.736614E-02 | 1.634679E-02 | 1.809532E-02 | -7.598064E-02 |
| x^6 y^4 | 1.624498E-03 | -1.082675E-04 | 2.713110E+00 | 4.209917E-01 | -4.801981E-03 | 1.081320E-01 | 4.069368E-02 | -1.156858E-01 |
| x^4 y^6 | 6.871212E-03 | -2.036203E-06 | 2.012507E+01 | 7.872400E-01 | -1.317604E-01 | 2.116470E-01 | 2.711080E-02 | -7.226866E-02 |
| x^2 y^8 | -2.161491E-02 | -6.824072E-06 | 7.700998E+01 | 1.077018E+00 | -8.261428E-02 | 4.277131E-01 | 7.919214E-03 | -2.821365E-02 |
| x^0 y^10 | -9.354924E-03 | -1.355903E-07 | 2.991161E+02 | 5.760941E-01 | 8.770952E-04 | -7.512198E-01 | 2.097660E-03 | -5.933799E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -41.863 | -2.264 | 0 | 0 | decenter first |
| 3 | 0 | 41.863 | 2.264 | 0 | 0 | tilts first |
| 4 | 0 | -305.565 | -5.116 | 0 | 0 | decenter first |
| 6 | 0 | 305.565 | 5.116 | 0 | 0 | tilts first |
| 7 | 0 | -393.410 | -17.824 | 0 | 0 | decenter first |
| 9 | 0 | 393.410 | 17.824 | 0 | 0 | tilts first |
| 10 | 0 | -1000.286 | -32.141 | 0 | 0 | decenter first |
| 12 | 0 | 1000.286 | 32.141 | 0 | 0 | tilts first |
| 13 | 0 | -722.988 | -13.194 | 0 | 0 | decenter first |
| 15 | 0 | 722.988 | 13.194 | 0 | 0 | tilts first |
| 16 | 0 | -762.038 | -8.719 | 0 | 0 | decenter first |
| 18 | 0 | 762.038 | 8.719 | 0 | 0 | tilts first |
| 19 | 0 | -410.542 | -14.430 | 0 | 0 | decenter first |
| 21 | 0 | 410.542 | 14.430 | 0 | 0 | tilts first |
| 22 | 0 | -460.460 | -1.524 | 0 | 0 | decenter first |
| 24 | 0 | 460.460 | 1.524 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.7 |  | 0.004 | printed | text |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 13.3 | deg | 0.1 | printed | table 20, CRA center |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 10.4 | deg | 0.1 | printed | table 20, CRA center |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 23.1 | deg | 0.1 | printed | table 20, CRA center |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 8.8 | deg | 0.1 | printed | table 20, CRA center |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 10.1 | deg | 0.1 | printed | table 20, CRA center |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 5.7 | deg | 0.1 | printed | table 20, CRA center |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 0.0 | deg | 0.1 | printed | table 20, CRA center |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 7.2 | deg | 0.1 | printed | table 20, CRA center |

## Printed but not compared

- The greatest angle of incidence on each mirror, the distance between the last mirrors and the
  wafer, the wavefront: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 6 um (rms) in the middle of the field, and within 6.5 um at its edges and corners. At the
  wafer that is 1.5 um and 1.6 um. The magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field is not printed. It was found by tracing: at this place all eight printed
  angles of incidence come out, to a tenth of a degree.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
