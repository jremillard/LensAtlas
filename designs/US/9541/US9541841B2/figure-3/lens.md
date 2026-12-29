# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x, NA 0.5

- lens: US9541841B2/figure-3
- source: US9541841B2
- example: FIG. 3, tables 6 to 10
- type: lithography, mirrors
- elements: 8
- surfaces: biconic with XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.5
- wavelength_um: 0.0135
- reading: AI

## Description

Eight freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system and projection exposure
installation for microlithography including same". The mirrors are XY polynomials up to order 12,
symmetric in x, and each is shifted and tilted. The last mirror has a hole for the light, so the
middle of the light cone is blocked. These mirrors are biconic, with an XY polynomial on top. The
patent prints the angle at which the middle ray meets each mirror, which tests every mirror one by
one.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)) + the sum of the
  coefficients times x^i y^j. The patent prints the curvatures 1/Rx and 1/Ry with seven digits, see
  below. The radii are calculated from them. The patent prints X2Y3 for x^2 y^3.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" 6.245 of mirror 8 is
  a tilt about x of -6.245 here, and so on.

## System

- Object at a distance of 571.386 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.5.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1).
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

Printed curvatures, from which the radii of the next table are calculated:

| mirror | CUY | CUX |
|---|---|---|
| 8 | -1.539882E-03 | -1.539417E-03 |
| 7 | -1.553621E-03 | -1.151694E-03 |
| 6 | -3.587785E-04 | -3.559319E-04 |
| 5 | 5.929396E-04 | 6.218510E-04 |
| 4 | 1.027445E-03 | 1.288449E-03 |
| 3 | 6.217879E-04 | 5.986679E-04 |
| 2 | 1.157019E-03 | 9.349540E-04 |
| 1 | 7.419373E-04 | 7.285297E-04 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -649.40040860274, x: -649.59656805141 | 0 | mirror | mirror 8 |
| 3 | coordinate break |  | -509.127 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: -643.65762306251, x: -868.28619407586 | 0 | mirror | mirror 7 |
| 6 | coordinate break |  | 1348.747 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: -2787.2350210506, x: -2809.5262043104 | 0 | mirror | mirror 6 |
| 9 | coordinate break |  | -568.726 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: 1686.5124204894, x: 1608.1022624391 | 0 | mirror | mirror 5 |
| 12 | coordinate break |  | 587.610 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: 973.28810787925, x: 776.12695574291 | 0 | mirror | mirror 4 |
| 15 | coordinate break |  | -448.515 |  |  |
| 16 | sphere | infinity | -396.964 | air | plane of the stop |
| 17 | coordinate break |  | 0 |  |  |
| 18 | biconic with XY polynomial | y: 1608.2654551496, x: 1670.3751779576 | 0 | mirror | mirror 3 |
| 19 | coordinate break |  | 684.322 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | biconic with XY polynomial | y: 864.29004190942, x: 1069.5713371995 | 0 | mirror | mirror 2 |
| 22 | coordinate break |  | -647.607 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | biconic with XY polynomial | y: 1347.8227877207, x: 1372.6276361828 | 0 | mirror | mirror 1 |
| 25 | coordinate break |  | 1023.241 |  |  |
| 26 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 18 | surface 21 | surface 24 |
|---|---|---|---|---|---|---|---|---|
| Kx | -1.020125E+00 | 9.748205E+00 | -6.519853E+00 | 1.557560E+00 | -3.192656E+00 | 9.523434E+00 | -1.629706E+00 | 2.962804E+00 |
| Ky | -9.924827E-01 | 5.723258E+00 | -9.628619E+00 | -8.760332E+00 | -1.054227E-01 | -4.603443E+00 | 6.272841E+00 | 5.954480E+00 |
| x^0 y^1 | 8.671319E-04 | 1.521800E-03 | -1.388342E-03 | 1.085084E-03 | 1.091377E-03 | 2.245603E-03 | 1.936345E-03 | -3.651545E-03 |
| x^2 y^0 | -1.567505E-06 | 1.319409E-05 | 1.090480E-05 | 6.614097E-06 | -3.493007E-05 | -1.929366E-05 | 5.784845E-06 | -7.828291E-07 |
| x^0 y^2 | -1.687162E-07 | 1.397987E-05 | -8.314963E-06 | -5.228950E-05 | -3.806748E-05 | 8.515994E-06 | 5.463100E-05 | 2.275991E-06 |
| x^2 y^1 | 1.072245E-08 | 4.690675E-07 | -2.856840E-08 | -8.688776E-08 | -8.243271E-07 | -2.631002E-07 | -7.769386E-07 | -3.403936E-08 |
| x^0 y^3 | -2.575163E-08 | -5.109825E-07 | 6.662485E-09 | 2.031726E-08 | -6.799423E-08 | -3.140493E-08 | 5.419380E-08 | -1.116515E-08 |
| x^4 y^0 | -4.979715E-10 | 6.742746E-11 | -4.523549E-11 | -7.042158E-11 | 3.751338E-10 | -4.186252E-10 | 5.505780E-10 | -1.163498E-10 |
| x^2 y^2 | -9.555778E-10 | 4.367088E-10 | -2.742838E-10 | -6.982697E-11 | -3.337873E-09 | -2.957401E-10 | -4.061254E-10 | -4.476013E-10 |
| x^0 y^4 | -4.951725E-10 | -3.523428E-09 | -2.925737E-12 | 2.672525E-10 | 4.193072E-10 | 2.016701E-10 | -1.787999E-09 | -3.118002E-10 |
| x^4 y^1 | 3.470478E-14 | 1.805977E-12 | -5.402053E-14 | -3.180062E-14 | 3.935045E-12 | -5.200483E-13 | -1.661100E-12 | -1.525536E-14 |
| x^2 y^3 | -6.140410E-14 | 2.341783E-12 | 8.849200E-14 | 9.283753E-14 | 4.908145E-13 | -4.950739E-14 | 1.836982E-13 | -8.020507E-15 |
| x^0 y^5 | -2.861989E-14 | 3.146241E-12 | 9.059537E-14 | 2.813392E-15 | -3.374316E-13 | 1.564751E-13 | -1.344679E-12 | -8.854265E-15 |
| x^6 y^0 | -6.305164E-16 | 9.856099E-15 | -3.681521E-18 | -4.720919E-17 | -2.884068E-15 | -1.008702E-15 | 8.611069E-16 | -1.698011E-16 |
| x^4 y^2 | -1.808028E-15 | 3.812533E-14 | -5.159626E-16 | -4.326056E-16 | -2.693415E-14 | -1.910618E-16 | 1.164712E-14 | -8.212424E-16 |
| x^2 y^4 | -1.902746E-15 | 4.903754E-14 | -1.402602E-16 | -3.028284E-16 | -1.116038E-14 | 1.041387E-16 | 4.351373E-15 | -1.345437E-15 |
| x^0 y^6 | -6.576415E-16 | 9.808178E-15 | -5.672955E-16 | -1.090624E-15 | -3.276193E-14 | -9.559745E-17 | -3.359677E-15 | -7.093279E-16 |
| x^6 y^1 | 7.608342E-20 | 5.198938E-17 | -6.722422E-20 | 4.503663E-21 | 2.750064E-17 | -5.457167E-19 | -8.740297E-18 | -2.051373E-20 |
| x^4 y^3 | -6.165900E-20 | -1.819882E-16 | 9.500004E-19 | 5.093327E-19 | 6.975048E-17 | -1.165108E-18 | -2.021349E-17 | 1.682317E-20 |
| x^2 y^5 | -6.450596E-20 | -5.028167E-16 | -7.487236E-19 | -5.355581E-20 | 1.183273E-16 | -3.883413E-18 | -6.481105E-17 | -3.155240E-19 |
| x^0 y^7 | -1.882361E-19 | -6.370290E-16 | -3.184960E-17 | -7.831759E-18 | -3.265250E-16 | -1.053943E-18 | 6.908952E-19 | -6.833199E-19 |
| x^8 y^0 | -1.048693E-21 | 9.353875E-20 | -2.946548E-23 | -4.981399E-23 | -2.162296E-20 | -2.478984E-21 | -2.350868E-21 | -2.532522E-22 |
| x^6 y^2 | -4.067809E-21 | 1.722737E-18 | -3.957637E-22 | -7.759929E-22 | -4.785098E-20 | -7.373039E-21 | -8.796115E-21 | -1.904058E-21 |
| x^4 y^4 | -6.392603E-21 | 2.388388E-18 | -3.474669E-21 | -1.388204E-21 | 1.683396E-19 | -2.039336E-20 | -2.006415E-19 | -4.681797E-21 |
| x^2 y^6 | -4.306011E-21 | 3.759365E-18 | -7.844708E-20 | -1.264070E-20 | 4.905048E-19 | -1.428111E-20 | 9.242057E-20 | -3.752270E-21 |
| x^0 y^8 | -1.082772E-21 | -5.593020E-19 | -4.955639E-20 | 1.477568E-20 | 7.238759E-19 | -3.541803E-21 | 3.326675E-19 | 3.674656E-22 |
| x^8 y^1 | 2.058752E-25 | -2.968341E-21 | 6.066676E-25 | 3.336149E-25 | 1.589975E-22 | -9.625900E-24 | 9.610817E-23 | 1.506119E-25 |
| x^6 y^3 | 4.345645E-26 | -4.929237E-21 | 3.793145E-26 | 3.825804E-25 | -1.474407E-21 | -4.144074E-23 | -3.677055E-24 | -3.245025E-25 |
| x^4 y^5 | -1.183496E-25 | -1.544217E-20 | -1.516723E-22 | -1.883906E-23 | -4.165343E-21 | -9.037933E-23 | -1.926351E-21 | -3.911754E-24 |
| x^2 y^7 | -1.450042E-24 | 1.779423E-20 | -2.735220E-22 | -6.966515E-23 | -9.400947E-21 | 2.786980E-23 | 4.013551E-21 | 8.792942E-24 |
| x^0 y^9 | -1.527039E-26 | -1.726700E-20 | 2.024284E-21 | 2.056314E-22 | 1.386113E-20 | -3.146782E-24 | 1.953746E-20 | 5.151478E-23 |
| x^10 y^0 | -1.411035E-27 | -8.771443E-24 | 6.620612E-28 | 2.588514E-28 | 8.591541E-25 | 1.262613E-26 | 1.375325E-25 | -4.652204E-28 |
| x^8 y^2 | -6.891715E-27 | -7.870459E-23 | -3.199795E-27 | -4.963208E-28 | 2.599535E-24 | 7.040240E-26 | 1.287845E-24 | -2.617173E-28 |
| x^6 y^4 | -1.433007E-26 | -6.024561E-23 | 1.036352E-25 | 2.197353E-26 | 4.964855E-24 | -1.373430E-25 | 2.423392E-24 | -3.657864E-27 |
| x^4 y^6 | -1.323910E-26 | -2.258730E-22 | 1.645668E-24 | 1.595079E-25 | 5.435471E-23 | 4.952299E-26 | -1.402876E-23 | -2.389771E-26 |
| x^2 y^8 | -8.099107E-27 | -9.345620E-23 | 6.065340E-24 | 5.211054E-25 | 3.747807E-23 | -4.557618E-26 | -6.552825E-23 | -5.174888E-26 |
| x^0 y^10 | -1.810577E-27 | -2.114658E-22 | 1.576822E-24 | -7.995265E-25 | -1.077115E-22 | -5.770569E-27 | -2.086050E-22 | -2.572373E-25 |
| x^10 y^1 | 3.249450E-31 | -4.285480E-27 | -1.101536E-29 | -3.314654E-30 | -1.356543E-26 | -5.009489E-29 | -6.739292E-27 | -2.645758E-30 |
| x^8 y^3 | -7.455346E-32 | -1.954962E-25 | -6.868487E-29 | -8.913572E-30 | 6.042362E-27 | -3.066405E-28 | -9.082187E-27 | -5.883114E-31 |
| x^6 y^5 | -4.676823E-30 | 8.006701E-25 | 8.535223E-28 | 3.459287E-29 | 4.563692E-26 | -1.819436E-28 | -3.852574E-27 | -4.357043E-30 |
| x^4 y^7 | -8.988744E-30 | -3.936304E-25 | 8.691189E-27 | 2.463778E-28 | 1.280972E-25 | -2.145886E-29 | 2.020888E-25 | 6.629792E-29 |
| x^2 y^9 | -4.216956E-30 | -6.775848E-26 | -1.018924E-26 | 4.209008E-28 | 1.831560E-25 | -2.613061E-28 | -3.741517E-26 | -1.719983E-28 |
| x^0 y^11 | -2.307631E-30 | 2.393434E-25 | -4.040419E-26 | -2.068381E-28 | -6.801747E-26 | 2.667983E-28 | -5.743323E-25 | -4.642218E-28 |
| x^12 y^0 | -7.564717E-33 | 1.773638E-28 | -1.995442E-33 | -3.113321E-34 | -4.962684E-30 | -6.319848E-32 | 1.896343E-30 | 8.294632E-34 |
| x^10 y^2 | -4.336386E-32 | 1.577632E-27 | 6.214010E-32 | 5.440575E-33 | 3.520618E-29 | -4.242030E-31 | 4.305639E-29 | -1.124264E-32 |
| x^8 y^4 | -9.938731E-32 | 4.834034E-27 | -1.467594E-30 | -2.556410E-31 | -4.060290E-28 | -2.424088E-30 | -1.342743E-28 | -1.236651E-31 |
| x^6 y^6 | -1.359229E-31 | 8.712680E-27 | -1.981651E-29 | -1.489932E-30 | -1.178119E-27 | -4.615792E-31 | 1.941911E-28 | -1.169995E-32 |
| x^4 y^8 | -1.095008E-31 | 4.340013E-27 | -8.319439E-29 | -3.228060E-30 | -3.110456E-27 | -1.682011E-30 | -4.425394E-28 | -2.506850E-31 |
| x^2 y^10 | -4.145032E-32 | 5.119961E-27 | -9.286866E-29 | -7.914690E-30 | 2.335325E-28 | -4.609674E-32 | 1.921009E-27 | 4.513020E-31 |
| x^0 y^12 | -7.710697E-33 | 5.298204E-27 | -4.364689E-28 | -5.829507E-30 | 8.292815E-28 | -5.129033E-31 | 7.029922E-27 | 2.521631E-30 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0.003 | -6.245 | 0 | 0 | decenter first |
| 3 | 0 | -0.003 | 6.245 | 0 | 0 | tilts first |
| 4 | 0 | -111.854 | -12.269 | 0 | 0 | decenter first |
| 6 | 0 | 111.854 | 12.269 | 0 | 0 | tilts first |
| 7 | 0 | 174.171 | -19.808 | 0 | 0 | decenter first |
| 9 | 0 | -174.171 | 19.808 | 0 | 0 | tilts first |
| 10 | 0 | -125.695 | -10.671 | 0 | 0 | decenter first |
| 12 | 0 | 125.695 | 10.671 | 0 | 0 | tilts first |
| 13 | 0 | -193.504 | -8.189 | 0 | 0 | decenter first |
| 15 | 0 | 193.504 | 8.189 | 0 | 0 | tilts first |
| 17 | 0 | -549.554 | -6.659 | 0 | 0 | decenter first |
| 19 | 0 | 549.554 | 6.659 | 0 | 0 | tilts first |
| 20 | 0 | -667.450 | -4.826 | 0 | 0 | decenter first |
| 22 | 0 | 667.450 | 4.826 | 0 | 0 | tilts first |
| 23 | 0 | -893.065 | -5.399 | 0 | 0 | decenter first |
| 25 | 0 | 893.065 | 5.399 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 4 |  | 0.02 | printed | text, 4x smaller at the wafer |
| nao | numerical aperture at the mask |  | 0.125 |  | 0.001 | printed | calculated from the printed values at the wafer |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 13.6 | deg | 0.1 | printed | table 10, CRA center |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 14.5 | deg | 0.1 | printed | table 10, CRA center |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 16.3 | deg | 0.1 | printed | table 10, CRA center |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 14.7 | deg | 0.1 | printed | table 10, CRA center |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 17.2 | deg | 0.1 | printed | table 10, CRA center |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 7.9 | deg | 0.1 | printed | table 10, CRA center |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 0.2 | deg | 0.1 | printed | table 10, CRA center |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 6.2 | deg | 0.1 | printed | table 10, CRA center |

## Printed but not compared

- The greatest angle of incidence on each mirror, the distance between the last mirrors and the
  wafer, the wavefront: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 2.6 um (rms) in the middle of the field, and within 2.7 um at its edges and corners. At the
  wafer that is 0.64 um and 0.68 um. The magnification comes out as 1/4.000 in x and 1/4.000 in y.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- The table also shifts the mask by -1036.690 mm in y. This is left out here, because it does not
  change the picture. In the axes used here the picture is at y = -1036.745.
