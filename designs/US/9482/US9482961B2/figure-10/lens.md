# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.35, telecentric at the mask, first design

- lens: US9482961B2/figure-10
- source: US9482961B2
- example: FIG. 10, tables 1A and 1B
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.35
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Microlithography projection optical system, tool and
method of production". The mirrors are XY polynomials up to order 10, symmetric in x, and each is
shifted and tilted. The middle rays of all points of the mask are parallel (within 0.1 deg). The
patent prints the angle at which the middle ray meets each mirror, which tests every mirror one by
one.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -5.944 of mirror 1
  is a tilt about x of +5.944 here, and so on.

## System

- Object at a distance of 1070.002 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 110.02), (52, 110.02), (0, 106.02), (0, 114.02).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -7.01 deg.
- Stop: the patent puts it at mirror 2, surface 5. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -2069.710 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -907.121 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 1710.596 | 0 | mirror | mirror 2, stop here |
| 6 | coordinate break |  | 907.500 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 414.111 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -319.107 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 618.022 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1223.709 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 406.139 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -436.552 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 522.609 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 461.570 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -2.012543E+00 | -7.790981E+00 | -9.061196E-01 | -4.714699E-01 | 5.253415E+00 | 1.051556E-01 |
| x^0 y^1 | -1.801229E-01 | -2.676895E-01 | 6.249715E-03 | 2.914352E-02 | 3.699848E-02 | 6.762162E-04 |
| x^2 y^0 | -3.718177E-05 | -1.568640E-04 | -4.213586E-04 | -1.680785E-04 | -6.132874E-05 | 2.479745E-06 |
| x^0 y^2 | -5.757281E-05 | -1.359112E-04 | -3.015850E-04 | -9.908817E-05 | -6.383717E-05 | 1.909227E-06 |
| x^2 y^1 | -3.283304E-08 | -1.421641E-07 | -4.802304E-08 | -4.234719E-08 | 5.460366E-07 | -5.398408E-09 |
| x^0 y^3 | -7.289267E-08 | -9.447144E-08 | 3.714670E-07 | 1.405667E-07 | 2.644773E-08 | -4.741511E-09 |
| x^4 y^0 | -3.792148E-11 | 2.173390E-10 | -8.723035E-10 | -2.377992E-11 | 1.030821E-09 | -1.926536E-11 |
| x^2 y^2 | -1.087876E-10 | 5.689855E-10 | -5.959943E-10 | -4.401654E-10 | 2.045233E-09 | -4.586698E-11 |
| x^0 y^4 | -1.237594E-10 | 2.990476E-10 | 8.549602E-10 | -4.022663E-11 | 5.551510E-11 | -2.632066E-11 |
| x^4 y^1 | -3.587007E-14 | -1.028868E-12 | -8.033093E-12 | 1.716353E-13 | 5.551826E-12 | -2.577816E-14 |
| x^2 y^3 | 8.925822E-14 | 4.492952E-13 | -1.186636E-12 | -7.545064E-13 | -4.309344E-12 | -1.775797E-14 |
| x^0 y^5 | -7.423435E-14 | 5.791519E-13 | 8.705928E-14 | -2.700779E-13 | -7.302230E-12 | -9.309635E-15 |
| x^6 y^0 | 1.876383E-17 | 2.916278E-16 | -2.307341E-14 | -1.670466E-15 | 8.878140E-15 | -3.351380E-17 |
| x^4 y^2 | -3.009967E-16 | -3.620666E-16 | -2.232847E-14 | 1.589023E-15 | 4.463758E-14 | -1.408427E-16 |
| x^2 y^4 | 1.992400E-16 | 3.916129E-16 | 1.756497E-15 | 3.477633E-16 | 1.478648E-13 | -1.372823E-16 |
| x^0 y^6 | 8.315953E-18 | -6.580116E-16 | 8.232062E-16 | 1.253553E-16 | 3.691569E-14 | -3.799352E-17 |
| x^6 y^1 | -2.621825E-20 | -1.237101E-17 | -3.125465E-16 | -7.682746E-18 | 3.293829E-16 | -1.214309E-19 |
| x^4 y^3 | -1.344388E-18 | 3.730815E-17 | 1.376670E-16 | 5.918289E-18 | 8.409538E-16 | 5.369262E-20 |
| x^2 y^5 | -6.157858E-19 | 3.202677E-17 | 4.387074E-19 | 2.707480E-18 | 4.875870E-16 | -1.363873E-20 |
| x^0 y^7 | 2.770009E-20 | 8.487049E-18 | 2.518948E-18 | 1.820744E-19 | 1.274511E-16 | 2.776746E-21 |
| x^8 y^0 | 2.265356E-23 | -1.881878E-20 | 6.916970E-19 | 3.815768E-20 | -1.030207E-19 | -2.085793E-23 |
| x^6 y^2 | -1.848041E-22 | -1.667898E-19 | -1.070800E-18 | 1.947584E-20 | -6.071205E-19 | -1.191227E-22 |
| x^4 y^4 | -1.617091E-21 | -4.471313E-20 | -2.039154E-19 | -1.469302E-21 | 8.581801E-18 | -2.848570E-22 |
| x^2 y^6 | -1.152811E-21 | -1.417078E-19 | -4.885470E-20 | 8.329380E-22 | 2.867618E-18 | 8.073429E-24 |
| x^0 y^8 | 5.021474E-23 | -1.270497E-20 | -2.834042E-20 | -1.011971E-21 | 1.813992E-18 | -6.757839E-23 |
| x^8 y^1 | 0 | 0 | 7.973679E-21 | 2.492982E-22 | 0 | -2.465296E-25 |
| x^6 y^3 | 0 | 0 | 7.629111E-22 | 1.401277E-22 | 0 | 2.930653E-25 |
| x^4 y^5 | 0 | 0 | -7.196032E-21 | -4.219890E-23 | 0 | 1.194933E-25 |
| x^2 y^7 | 0 | 0 | -1.090375E-22 | -3.791571E-24 | 0 | 5.412579E-25 |
| x^0 y^9 | 0 | 0 | -5.080252E-23 | 1.076602E-24 | 0 | 3.891280E-26 |
| x^10 y^0 | 0 | 0 | -6.129418E-25 | -1.289913E-27 | 0 | 0 |
| x^8 y^2 | 0 | 0 | 2.295090E-23 | 4.078311E-25 | 0 | 0 |
| x^6 y^4 | 0 | 0 | 5.951785E-24 | 1.728297E-25 | 0 | 0 |
| x^4 y^6 | 0 | 0 | -1.732732E-23 | -5.280557E-26 | 0 | 0 |
| x^2 y^8 | 0 | 0 | 0 | -1.410994E-27 | 0 | 0 |
| x^0 y^10 | 0 | 0 | 0 | 3.484416E-27 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 194.936 | 5.944 | 0 | 0 | decenter first |
| 3 | 0 | -194.936 | -5.944 | 0 | 0 | tilts first |
| 4 | 0 | -49.734 | 17.277 | 0 | 0 | decenter first |
| 6 | 0 | 49.734 | -17.277 | 0 | 0 | tilts first |
| 7 | 0 | 36.609 | 5.569 | 0 | 0 | decenter first |
| 9 | 0 | -36.609 | -5.569 | 0 | 0 | tilts first |
| 10 | 0 | 9.442 | 0.579 | 0 | 0 | decenter first |
| 12 | 0 | -9.442 | -0.579 | 0 | 0 | tilts first |
| 13 | 0 | 30.019 | -0.301 | 0 | 0 | decenter first |
| 15 | 0 | -30.019 | 0.301 | 0 | 0 | tilts first |
| 16 | 0 | 40.956 | 0.924 | 0 | 0 | decenter first |
| 18 | 0 | -40.956 | -0.924 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.35 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 7 | deg | 0.1 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 31 | mm | 1 | printed | text |
| len | distance between mask and wafer | along z | 2000 | mm | 1 | printed | text, tracklength |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 4.38 | deg | 0.1 | printed | text, for the central field point |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 4.03 | deg | 0.1 | printed | text, for the central field point |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 18.37 | deg | 0.1 | printed | text, for the central field point |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 7.74 | deg | 0.1 | printed | text, for the central field point |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 12.64 | deg | 0.1 | printed | text, for the central field point |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 5.17 | deg | 0.1 | printed | text, for the central field point |

## Printed but not compared

- The path of the light of 5337 mm and the largest angles of incidence: see text.md. The error of
  the wavefront, where the patent gives it.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.65 um (rms) in the middle of the field, and within 0.69 um at its edges and corners. At
  the wafer that is 0.16 um and 0.17 um. The magnification comes out as 1/4.000 in x and 1/4.000 in
  y.
- The place of the field is not printed. At y = 79.24 at the wafer all six printed angles of
  incidence come out within 0.01 deg, and the printed object-image shift too.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
