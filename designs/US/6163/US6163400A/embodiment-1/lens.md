# Folded zoom lens from 4 blocks and plates with freeform mirrors, 2.8x

- lens: US6163400A/embodiment-1
- source: US6163400A
- example: Numerical Example 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 3.95
- half_field_deg: 32.8
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small video camera, 27 to 10 degrees to the side. The light goes through blocks
of glass with curved mirrors inside and curved faces where the light goes in and out. The mirrors
are tilted and have no axis of symmetry, only a plane. The blocks move along one direction to
zoom. By Canon, from the patent "Variable magnification optical system and image pickup apparatus
using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from surface 1. The angle turns counterclockwise, from z towards +y. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives a surface as z = the sum of C_mn x^m y^n, with C_02 for y²,
  C_20 for x², C_21 for x²y and so on. There is no base curve (radius infinity).
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 50, plane.

| position | d1 | d12 | d25 | d38 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.37 | -2.58 | 2 | 1.3 | 32.8 | 21.2 | 27.3 |
| 2 | 2.23 | 2.14 | -3.54 | 2.96 | 1.4 | 23.3 | 14.5 | 19.0 |
| 3 | 3.77 | 0.6 | -6.68 | 6.1 | 2.4 | 12.2 | 7.4 | 9.8 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | d1 | air | stop, surface 1 in the patent |
| 2 | sphere | 8 | 6 | 1.49171 / 57.4 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.3209927 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 6.1487804 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -6.5808965 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 8.660254 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -10 | d12 | air | surface 7 in the patent |
| 13 | sphere | -12 | 5 | 1.49171 / 57.4 | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -6.9241016 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 5.6585898 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -6.93 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 5.6573193 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -5.1961524 | mirror | mirror inside the prism, surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | -14.93 | d25 | air | surface 14 in the patent |
| 26 | sphere | 7.534 | -6 | 1.49171 / 57.4 | surface 15 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 6.9291016 | mirror | mirror inside the prism, surface 16 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | -5.6585898 | mirror | mirror inside the prism, surface 17 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 6.93 | mirror | mirror inside the prism, surface 18 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | -5.6573193 | mirror | mirror inside the prism, surface 19 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 5.1961524 | mirror | mirror inside the prism, surface 20 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | sphere | 30 | d38 | air | surface 21 in the patent |
| 39 | sphere | -30 | 6 | 1.49171 / 57.4 | surface 22 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | XY polynomial | infinity | -6.0610889 | mirror | mirror inside the prism, surface 23 in the patent |
| 42 | coordinate break |  | 0 |  |  |
| 43 | XY polynomial | infinity | 6.0621778 | mirror | mirror inside the prism, surface 24 in the patent |
| 44 | coordinate break |  | 0 |  |  |
| 45 | XY polynomial | infinity | -6.0660889 | mirror | mirror inside the prism, surface 25 in the patent |
| 46 | coordinate break |  | 0 |  |  |
| 47 | XY polynomial | infinity | 4.330127 | mirror | mirror inside the prism, surface 26 in the patent |
| 48 | coordinate break |  | 0 |  |  |
| 49 | sphere | infinity | 5.03 | air | surface 27 in the patent |
| 50 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 | surface 28 | surface 30 | surface 32 | surface 34 | surface 36 | surface 41 | surface 43 | surface 45 | surface 47 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0749223 | 0.0488503 | -0.021528 | 0.0303003 | -0.0395966 | 0.00831457 | -0.0351213 | -0.0326663 | -0.0417078 | 0.0167701 | 0.0116537 | 0.0349337 | 0.0813819 | 0.0355567 | -0.0416684 | 0.0497733 | -0.023204 | 0.0257337 |
| x^0 y^2 | -0.0184196 | 0.0296556 | -0.0295072 | 0.0505444 | -0.0353929 | -0.0104617 | -0.0203948 | -0.00577779 | -0.0247289 | 0.0233599 | 0.00718854 | 0.0286558 | 0.01981 | 0.0204775 | -0.0223268 | 0.00696658 | -0.0131495 | 0.0235321 |
| x^2 y^1 | -0.00157189 | 0.00676734 | -0.00424169 | 0.0010851 | -0.00111417 | 0.00155415 | -0.0018598 | 0.00552393 | -4.612810E-04 | 0.00263999 | -0.00151419 | -5.004300E-05 | -0.0145926 | -6.987020E-04 | -7.786190E-04 | 0.00597223 | -0.00126858 | 2.886210E-04 |
| x^0 y^3 | 0.0017547 | -8.029430E-04 | 6.055450E-04 | -0.00120403 | 1.478570E-04 | -4.683250E-04 | 3.460970E-04 | 3.630910E-04 | 1.218290E-04 | -4.449270E-04 | 4.427430E-04 | -4.111970E-04 | -3.041750E-04 | -3.421670E-04 | 9.989180E-04 | -0.00163344 | 0.00220965 | 5.825910E-04 |
| x^4 y^0 | 1.373240E-04 | 1.003960E-04 | 8.989520E-06 | 4.874870E-05 | -1.663780E-06 | 3.362150E-04 | -1.516540E-04 | -7.625000E-04 | -1.068060E-04 | 1.713850E-04 | 3.101510E-04 | 9.820730E-05 | 0.001233 | 4.801870E-05 | 3.187290E-04 | -0.00285668 | -9.206730E-05 | 2.658660E-05 |
| x^2 y^2 | -3.983390E-04 | 3.134220E-04 | 2.868910E-04 | -4.033120E-05 | -4.739750E-05 | -1.163540E-04 | -4.092940E-06 | -8.058210E-04 | -1.554760E-04 | -1.192340E-04 | -4.491030E-04 | -1.336380E-05 | -3.463640E-04 | -2.142500E-05 | 5.444330E-05 | -2.695560E-04 | 1.607670E-04 | 1.158920E-04 |
| x^0 y^4 | 5.945630E-05 | 2.690220E-05 | -4.534580E-06 | 1.959980E-04 | -5.705660E-05 | -5.969130E-05 | -6.632840E-05 | -4.298210E-05 | -3.091890E-05 | -1.362960E-04 | 2.168650E-05 | 5.953320E-05 | 1.767490E-04 | 1.368200E-05 | -9.699240E-05 | 2.331470E-05 | 1.561580E-04 | 3.823610E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 5 | 0 | -3.6482806 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -3.55 | 0 | 0 | 0 | decenter first |
| 9 | 0 | -3.7984472 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -5 | 30 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 30 | 0 | 0 | decenter first |
| 16 | 0 | 3.9928958 | -15 | 0 | 0 | decenter first |
| 18 | 0 | 5.6573193 | -15 | 0 | 0 | decenter first |
| 20 | 0 | 4 | -15 | 0 | 0 | decenter first |
| 22 | 0 | 5.6585898 | -15 | 0 | 0 | decenter first |
| 24 | 0 | 3 | 30 | 0 | 0 | decenter first |
| 27 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 29 | 0 | 4.001556 | 15 | 0 | 0 | decenter first |
| 31 | 0 | 5.6573193 | 15 | 0 | 0 | decenter first |
| 33 | 0 | 4 | 15 | 0 | 0 | decenter first |
| 35 | 0 | 5.6585898 | 15 | 0 | 0 | decenter first |
| 37 | 0 | 3 | -30 | 0 | 0 | decenter first |
| 40 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 42 | 0 | -3.4981139 | 0 | 0 | 0 | decenter first |
| 44 | 0 | -3.5 | 0 | 0 | 0 | decenter first |
| 46 | 0 | -3.5067742 | 0 | 0 | 0 | decenter first |
| 48 | 0 | -2.5 | 30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y1 | image height in y, mean of the two sides | position 1, fields (0, 27.3) and (0, -27.3) | 1.88 | mm | 0.12 | printed | image size and angle of view |
| height_x1 | image height in x | position 1, field (21.2, 0) | 1.41 | mm | 0.092 | printed | image size and angle of view |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y2 | image height in y, mean of the two sides | position 2, fields (0, 19) and (0, -19) | 1.88 | mm | 0.094 | printed | image size and angle of view |
| height_x2 | image height in x | position 2, field (14.5, 0) | 1.41 | mm | 0.07 | printed | image size and angle of view |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y3 | image height in y, mean of the two sides | position 3, fields (0, 9.8) and (0, -9.8) | 1.88 | mm | 0.094 | printed | image size and angle of view |
| height_x3 | image height in x | position 3, field (7.4, 0) | 1.41 | mm | 0.07 | printed | image size and angle of view |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: C02 of surface 24 is printed as 6.96658e-02. With 6.96658e-03 all three positions are
  sharp to 0.02 mm, with the printed number no position is.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.004 to 0.018 mm (rms diameter).
- Focal length: the patent prints none for this one. Traced with rays close to the middle ray it
  is 3.95 mm in x and 4.36 mm in y at the wide end, 11.01 and 10.99 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
