# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 6x, NA 0.55

- lens: US9459539B2/figure-3
- source: US9459539B2
- example: FIG. 3, table 2 of the text
- type: lithography, mirrors
- elements: 8
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.55
- magnification: 0.16667
- wavelength_um: 0.0135
- reading: AI

## Description

Eight freeform mirrors that image a mask onto a wafer, six times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical unit for a projection exposure
apparatus". The mirrors are XY polynomials up to order 14, symmetric in x, and each is shifted and
tilted. The light goes up and down between two groups of mirrors, the odd ones near the wafer and
the even ones near the mask, so it meets most mirrors nearly head-on. The last mirror has a hole for
the light, so the middle of the light cone is blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent lists the powers in the columns m (for x) and n (for y).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and turned about x on its own, and then the axes go back. The y and z
  of the patent count from the middle of the mask. The printed tilts have the same sign as here.
- The patent turns the z axis around at each mirror, so that it follows the light. LensAtlas keeps
  one direction. So the radius and all coefficients of the mirrors 2, 4, 6 and 8 have the opposite
  sign of the patent here. The first two coefficients of mirror 2, for example, are printed as
  5.531188E-04 and 1.735706E-07, the radius as 5682.803719.

## System

- Object at a distance of 1681.559286 from surface 1. The object is the mask.
- Numerical aperture at the object 0.091667.
- Fields, object height in mm as (x, y): (0, 0), (78, 0), (0, -9), (0, 9). The field of the wafer is
  26 mm in x and 3 mm in y.
- The middle of the light cone at the mask is tilted, so that it meets the wafer at a right angle:
  its slope angle in y is -8.338 deg.
- Stop: the patent divides it: mirror 8 limits the light in y, and a stop between mirrors 3 and 4 in
  x. No size is given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -2698.703988 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -1281.74682 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -5682.803719 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 1370.650142 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -5730.487805 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -1420.247299 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -2742.562772 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1599.623343 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | -6460.545033 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -1482.230253 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 2388.063697 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 1665.589504 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | 604.459307 | 0 | mirror | mirror 7 |
| 21 | coordinate break |  | -511.735529 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 651.782473 | 0 | mirror | mirror 8 |
| 24 | coordinate break |  | 578.462496 |  |  |
| 25 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0.000003 | 0 | 0.000001 | 0 | 0 | -0.000001 | 0 |
| x^2 y^0 | -3.206692E-05 | -5.531188E-04 | -7.762720E-05 | 1.995646E-04 | 9.715039E-05 | -3.290376E-06 | -5.305553E-04 | -6.540129E-05 |
| x^0 y^2 | -7.105339E-08 | -1.735706E-07 | 1.332866E-08 | 1.583595E-08 | -1.146491E-07 | -1.032672E-07 | 4.048672E-09 | 1.841211E-09 |
| x^2 y^1 | -1.172690E-08 | -5.302714E-07 | -1.096140E-07 | -2.140481E-07 | -4.331608E-08 | 2.511001E-09 | -1.025210E-06 | -1.516818E-08 |
| x^0 y^3 | 4.068800E-08 | 1.887750E-07 | 7.501636E-08 | -1.544779E-07 | -5.993206E-08 | 1.576147E-08 | 2.321303E-06 | 7.311920E-08 |
| x^4 y^0 | -8.368784E-12 | -7.424601E-10 | 2.435046E-11 | 6.744624E-12 | 1.662762E-11 | 3.243100E-12 | -3.233309E-11 | -6.909173E-11 |
| x^2 y^2 | -1.556193E-11 | -2.874257E-11 | 4.571203E-11 | -1.341065E-10 | -1.351266E-11 | 1.264917E-11 | 7.671287E-10 | -6.770168E-12 |
| x^0 y^4 | 3.200666E-11 | 4.264898E-11 | 7.081830E-11 | 1.637258E-11 | -7.564481E-11 | 3.801751E-11 | 6.831816E-09 | -2.123200E-11 |
| x^4 y^1 | -1.236649E-15 | -1.797144E-12 | -7.881402E-14 | -2.820052E-14 | -1.423297E-14 | 1.159264E-15 | -4.960281E-12 | -3.575756E-14 |
| x^2 y^3 | -6.209203E-15 | 2.836636E-14 | -4.359092E-14 | -1.107127E-13 | -8.326562E-14 | 2.399137E-14 | 2.688301E-12 | 9.769255E-14 |
| x^0 y^5 | 3.244306E-14 | -8.443360E-14 | 6.373677E-14 | -3.398922E-13 | -9.655053E-14 | 9.760976E-14 | 2.388630E-11 | 1.744858E-13 |
| x^6 y^0 | -1.663780E-18 | -2.198543E-15 | 2.194412E-17 | -3.208683E-18 | 4.754097E-18 | 2.911859E-18 | 1.079945E-15 | -9.381918E-17 |
| x^4 y^2 | -2.574459E-18 | -1.021929E-15 | 9.423257E-17 | -1.545096E-16 | -4.781026E-17 | 4.899941E-18 | 8.039020E-15 | -3.025751E-17 |
| x^2 y^4 | -3.796305E-18 | 2.647808E-16 | 2.580042E-17 | -2.564807E-16 | -1.945729E-16 | 4.460943E-17 | 3.135070E-14 | 5.623930E-17 |
| x^0 y^6 | 3.438858E-17 | 8.644946E-17 | 1.793392E-16 | 2.772012E-15 | -2.178435E-16 | 2.191150E-16 | 1.072397E-13 | -2.346161E-17 |
| x^6 y^1 | 3.597953E-22 | -8.223050E-18 | -7.787232E-20 | 8.853358E-21 | -5.342458E-21 | 8.495540E-22 | -2.656929E-17 | -5.495736E-20 |
| x^4 y^3 | -8.477748E-22 | -1.434572E-19 | -1.015673E-19 | 2.587192E-19 | -1.512317E-19 | -9.764803E-21 | -2.097562E-17 | 1.178691E-19 |
| x^2 y^5 | -7.968755E-21 | 3.440227E-20 | -3.353833E-20 | 5.322595E-18 | -6.266054E-19 | 7.412939E-20 | 1.453410E-16 | 5.210449E-19 |
| x^0 y^7 | 4.127765E-20 | -8.308287E-20 | 1.968964E-19 | 2.730652E-18 | -1.128368E-18 | 1.835851E-19 | 6.060908E-16 | 3.544791E-19 |
| x^8 y^0 | -2.158212E-24 | -6.003403E-21 | 1.743900E-23 | 3.144768E-23 | 2.380815E-23 | 2.176312E-23 | 6.462752E-21 | -1.938350E-22 |
| x^6 y^2 | -8.900650E-24 | -1.973750E-20 | 1.587572E-22 | 1.595782E-22 | -1.905603E-22 | 2.156428E-23 | 6.337702E-20 | -7.844922E-23 |
| x^4 y^4 | -1.578193E-23 | -1.031379E-20 | 9.337788E-23 | 3.410614E-21 | -1.254963E-21 | -2.465192E-22 | 1.628899E-19 | 3.019057E-22 |
| x^2 y^6 | -2.526798E-22 | -1.015151E-20 | -1.282198E-22 | -5.654867E-22 | -3.123694E-21 | -8.048673E-22 | 7.462386E-19 | 2.845790E-22 |
| x^0 y^8 | -3.918287E-22 | -3.343627E-21 | -1.212052E-21 | -1.708848E-20 | -1.245809E-22 | 2.612370E-22 | 4.858592E-18 | 7.013363E-23 |
| x^8 y^1 | -2.060555E-26 | -8.146386E-23 | -8.575044E-26 | -1.588911E-25 | -1.597070E-25 | -7.156647E-26 | -1.458292E-22 | -3.050572E-25 |
| x^6 y^3 | -3.616266E-26 | -4.780614E-23 | -3.065432E-25 | 1.088733E-24 | -3.707343E-25 | 4.151404E-25 | -4.855933E-22 | 1.006726E-25 |
| x^4 y^5 | 6.793562E-26 | 2.320583E-23 | -2.247170E-25 | 8.435209E-24 | 1.829501E-25 | 2.731159E-24 | 2.520911E-22 | 1.378994E-24 |
| x^2 y^7 | 2.590357E-25 | 5.718527E-23 | 1.392813E-24 | 1.636180E-22 | 2.416073E-24 | 3.106564E-24 | 7.316826E-22 | 1.992651E-24 |
| x^0 y^9 | -1.970770E-24 | -7.041532E-24 | 1.039128E-23 | 1.986233E-21 | 7.053502E-24 | 1.851092E-23 | 3.485923E-20 | 6.210769E-25 |
| x^10 y^0 | 3.257860E-29 | -2.810782E-25 | 2.125363E-29 | -1.420376E-28 | -1.691811E-28 | -3.840485E-28 | -4.087161E-26 | -2.227285E-28 |
| x^8 y^2 | 2.530387E-28 | 7.859377E-25 | 2.421136E-28 | 3.304161E-28 | 7.649645E-28 | -1.328537E-27 | 1.491561E-24 | -3.274771E-28 |
| x^6 y^4 | 1.114540E-28 | 1.774488E-24 | 6.643227E-28 | 9.994644E-27 | 5.984890E-27 | 1.098241E-28 | 4.671028E-24 | 1.420338E-27 |
| x^4 y^6 | 1.073432E-27 | 8.666873E-25 | 4.504809E-28 | 2.910366E-25 | 2.841490E-26 | 2.627083E-26 | 1.723476E-23 | 2.359880E-27 |
| x^2 y^8 | 1.318014E-26 | 7.659438E-25 | 9.778681E-27 | 6.135492E-24 | 3.026253E-26 | 6.295280E-26 | 4.198778E-23 | 1.663809E-27 |
| x^0 y^10 | 2.466246E-26 | 6.118991E-25 | 1.224805E-25 | 9.061634E-24 | 1.097859E-26 | 8.256725E-26 | 2.007244E-22 | 7.750512E-28 |
| x^10 y^1 | 2.270310E-31 | 2.057030E-27 | -1.620563E-31 | 1.061937E-30 | 4.016183E-31 | 6.560460E-31 | -2.560822E-27 | 5.897761E-31 |
| x^8 y^3 | 7.598035E-31 | 4.522324E-27 | -1.630738E-31 | 6.330513E-30 | -1.126837E-30 | -4.493388E-30 | -6.526619E-27 | -4.597771E-31 |
| x^6 y^5 | -4.584788E-31 | 6.696962E-28 | 8.764038E-31 | 1.311918E-28 | -1.034106E-29 | -3.732127E-29 | -2.330258E-27 | 9.356465E-31 |
| x^4 y^7 | -2.525518E-30 | -1.981460E-27 | 7.477529E-30 | 5.888738E-27 | -1.209326E-28 | -1.218412E-28 | 6.403293E-26 | 3.165683E-30 |
| x^2 y^9 | -1.130567E-29 | -3.324531E-27 | -2.954284E-29 | 2.167258E-27 | -2.237385E-28 | -1.322745E-28 | 8.460530E-25 | 1.900466E-30 |
| x^0 y^11 | 9.526245E-29 | 1.948070E-28 | 3.696116E-28 | -6.165269E-26 | -6.102741E-28 | -7.902176E-28 | 1.116863E-24 | 7.429745E-31 |
| x^12 y^0 | -2.398819E-34 | 1.214991E-29 | 5.204936E-35 | 5.090624E-34 | 8.685756E-34 | 3.378989E-33 | -1.675387E-30 | -4.085376E-34 |
| x^10 y^2 | -3.278943E-33 | -3.601632E-29 | 6.090520E-34 | 5.246345E-33 | -9.743468E-33 | 1.480537E-32 | -2.428015E-29 | -1.433489E-33 |
| x^8 y^4 | -3.359989E-33 | -1.056090E-28 | -5.849937E-34 | 7.999178E-32 | -5.523823E-32 | 4.099169E-32 | -1.416751E-28 | -4.083298E-33 |
| x^6 y^6 | 7.459062E-33 | -6.953210E-29 | -9.296601E-33 | 4.091452E-30 | -4.869357E-31 | -2.718419E-31 | -2.687394E-28 | 1.761690E-33 |
| x^4 y^8 | -2.393674E-32 | -4.126623E-30 | 1.562250E-33 | -7.121343E-30 | -1.145059E-30 | -1.239121E-30 | -1.046240E-27 | 4.623855E-33 |
| x^2 y^10 | -2.814475E-31 | -6.842388E-30 | -1.252686E-31 | -2.211444E-28 | -1.189543E-30 | -1.747696E-30 | 6.072556E-27 | 1.090113E-33 |
| x^0 y^12 | -2.365926E-31 | -1.524177E-29 | -1.176128E-31 | -3.577847E-28 | -2.671284E-31 | -1.261348E-30 | 5.871506E-27 | -1.527723E-33 |
| x^12 y^1 | -9.137131E-37 | -4.713512E-32 | -2.341365E-37 | -1.697182E-36 | -9.644333E-37 | -2.574546E-36 | 1.012895E-32 | -4.733108E-36 |
| x^10 y^3 | -4.404076E-36 | -1.300701E-31 | -3.213915E-36 | 3.004825E-35 | 1.538394E-36 | 2.061930E-35 | -6.287423E-32 | -5.121403E-36 |
| x^8 y^5 | -2.126795E-36 | -6.942879E-32 | -9.805395E-36 | 2.348145E-33 | -9.734647E-35 | 9.600310E-35 | -3.088422E-31 | 1.087030E-35 |
| x^6 y^7 | 1.568458E-35 | 4.002811E-32 | -2.396006E-35 | -6.044909E-34 | 2.448516E-34 | 1.006266E-33 | 2.679647E-31 | 4.899732E-35 |
| x^4 y^9 | 2.576407E-35 | 8.270918E-32 | -7.080660E-35 | -8.874834E-32 | 1.240459E-33 | 1.623314E-33 | -9.004797E-30 | 6.240736E-35 |
| x^2 y^11 | 1.418555E-34 | 7.946193E-32 | 4.646263E-34 | 1.282468E-31 | 1.409514E-33 | 2.124833E-33 | 1.849638E-29 | 3.439730E-35 |
| x^0 y^13 | -9.601065E-34 | 4.317008E-33 | -5.177220E-33 | 9.875435E-31 | 9.674186E-33 | 1.451787E-32 | 2.038632E-29 | 5.620443E-36 |
| x^14 y^0 | 6.345567E-40 | -2.249690E-34 | -3.712312E-41 | -7.360008E-40 | -2.144207E-39 | -1.189237E-38 | 4.712946E-35 | -4.121895E-39 |
| x^12 y^2 | 1.511836E-38 | 5.321257E-34 | 9.079119E-40 | -1.094625E-38 | 4.529315E-38 | -4.351859E-38 | 5.083565E-34 | -4.742796E-39 |
| x^10 y^4 | 2.676097E-38 | 2.148453E-33 | 8.769985E-39 | 5.314061E-37 | 1.333257E-37 | -3.358975E-37 | 3.135037E-33 | 3.595535E-38 |
| x^8 y^6 | -2.062877E-38 | 2.483086E-33 | 4.403764E-38 | 2.437232E-36 | 1.903534E-36 | 9.540309E-37 | 6.065480E-33 | 8.817221E-38 |
| x^6 y^8 | -1.513271E-37 | 5.499215E-34 | 1.438414E-37 | -3.230058E-35 | 6.785742E-36 | 5.976233E-36 | 1.369710E-32 | 1.111832E-37 |
| x^4 y^10 | 1.884868E-37 | -5.306734E-34 | -7.225219E-37 | 4.341459E-34 | 1.045198E-35 | 1.745640E-35 | -1.683155E-32 | 8.723742E-38 |
| x^2 y^12 | 2.289516E-36 | -2.201132E-34 | -3.897378E-37 | 4.842169E-33 | 9.547150E-36 | 1.681874E-35 | 1.953070E-32 | 4.459390E-38 |
| x^0 y^14 | -6.034072E-38 | 9.243085E-35 | -1.503839E-35 | 7.787575E-33 | -1.606013E-35 | -1.261646E-36 | 3.082212E-32 | 1.482044E-38 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -246.435154 | -1.077084 | 0 | 0 | decenter first |
| 3 | 0 | 246.435154 | 1.077084 | 0 | 0 | tilts first |
| 4 | 0 | -483.798707 | -2.151688 | 0 | 0 | decenter first |
| 6 | 0 | 483.798707 | 2.151688 | 0 | 0 | tilts first |
| 7 | 0 | -632.413744 | -2.435066 | 0 | 0 | decenter first |
| 9 | 0 | 632.413744 | 2.435066 | 0 | 0 | tilts first |
| 10 | 0 | -909.982093 | -3.841837 | 0 | 0 | decenter first |
| 12 | 0 | 909.982093 | 3.841837 | 0 | 0 | tilts first |
| 13 | 0 | -1004.318125 | -5.263644 | 0 | 0 | decenter first |
| 15 | 0 | 1004.318125 | 5.263644 | 0 | 0 | tilts first |
| 16 | 0 | -1371.191936 | 0.013583 | 0 | 0 | decenter first |
| 18 | 0 | 1371.191936 | -0.013583 | 0 | 0 | tilts first |
| 19 | 0 | -1784.286575 | 13.884862 | 0 | 0 | decenter first |
| 21 | 0 | 1784.286575 | -13.884862 | 0 | 0 | tilts first |
| 22 | 0 | -1658.216374 | 6.919762 | 0 | 0 | decenter first |
| 24 | 0 | 1658.216374 | -6.919762 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.16667 |  | 0.0005 | printed | text |
| na | numerical aperture at the wafer |  | 0.55 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 8.3 | deg | 0.1 | printed | text |

## Printed but not compared

- The largest angles of incidence on the mirrors, and the errors of the wavefront and of the
  distortion: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.21 um (rms) in the whole field. The magnification comes out as 1/6.0000 in x and 1/6.0000
  in y, and the angle of the middle ray at the mask as 8.338 deg.
- The first check without the turn of the z axis gave no picture. With it, the picture is sharp down
  to a fraction of a wavelength of visible light, so the reading is certain.
- The middle ray meets every mirror close to its vertex, within 0.007 mm. That tests the places and
  tilts of all mirrors.
- The table gives the y distance of the image plane as 0. The picture of the middle of the mask lies
  at y = -1658.212 on the wafer, nearly in line with mirror 8. The image is a plane, so its own y
  does not matter.
