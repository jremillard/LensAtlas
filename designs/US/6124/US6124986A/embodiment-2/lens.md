# Folded zoom lens from three blocks with five freeform mirrors each, 2.9x

- lens: US6124986A/embodiment-2
- source: US6124986A
- example: second table with a zoom, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 5.61
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small camera with a sensor. The light goes through three blocks with curved
mirrors inside and curved faces where the light goes in and out. The mirrors are tilted and have
no axis of symmetry, only a plane. The second and the third block move along one direction to
zoom. By Canon, from the patent "Zoom optical system and image pickup apparatus".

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
- Image: surface 41, plane.

| position | d14 | d27 | d40 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | -17.26 | 7 | -10.6 | 2.0 | 31.3 | 20.0 | 26.0 |
| 2 | -15.09 | 4.83 | -13.54 | 2.5 | 22.1 | 13.6 | 18.0 |
| 3 | -12.59 | 2.33 | -21.67 | 3.0 | 11.4 | 6.9 | 9.2 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 7 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.7117083 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 8.1732545 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -9.71 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 8.1736464 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -6.1806332 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | d14 | air | surface 8 in the patent |
| 15 | sphere | 26 | -8 | 1.51633 / 64.15 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 9.7117083 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -8.1732545 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 9.71 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -8.1736464 | mirror | mirror inside the prism, surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 8.8294759 | mirror | mirror inside the prism, surface 14 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 30 | d27 | air | surface 15 in the patent |
| 28 | sphere | -30 | 10 | 1.51633 / 64.15 | surface 16 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | -9.7117083 | mirror | mirror inside the prism, surface 17 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 8.1708353 | mirror | mirror inside the prism, surface 18 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | -9.71 | mirror | mirror inside the prism, surface 19 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 8.1736464 | mirror | mirror inside the prism, surface 20 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | XY polynomial | infinity | -7.0635807 | mirror | mirror inside the prism, surface 21 in the patent |
| 39 | coordinate break |  | 0 |  |  |
| 40 | sphere | infinity | d40 | air | surface 22 in the patent |
| 41 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 | surface 30 | surface 32 | surface 34 | surface 36 | surface 38 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0275157 | -0.0189178 | -0.0332521 | -0.0451122 | -0.0326223 | 0.0355795 | -0.0329864 | 0.0330804 | 0.0172074 | 0.0138319 | -0.0193096 | -0.0484881 | -0.0241342 | -0.0237145 | -0.0232003 |
| x^0 y^2 | -0.0244499 | -0.00933381 | -0.0249279 | -0.0280846 | -0.022495 | 0.0185321 | -4.833950E-04 | 0.020092 | 0.00625834 | 0.0203026 | -0.0158016 | -0.0260144 | -0.0209707 | -0.01601 | -0.0165909 |
| x^2 y^1 | 2.729190E-04 | -0.00149301 | 4.505100E-05 | 0.00718496 | 1.202870E-04 | -8.455720E-04 | 0.00190412 | 2.267880E-04 | -9.768570E-04 | -4.346490E-04 | 4.064810E-04 | 0.0052498 | 5.911290E-04 | 0.00180005 | -6.267650E-05 |
| x^0 y^3 | 1.458590E-04 | -0.00123387 | -6.836480E-05 | 4.691900E-04 | -1.282590E-05 | -9.527090E-05 | 3.427010E-04 | -1.185160E-04 | -2.657460E-04 | -1.565820E-04 | 1.294650E-04 | -7.520230E-04 | -1.556620E-04 | -6.188790E-04 | -1.049210E-04 |
| x^4 y^0 | 2.805870E-05 | 1.679900E-04 | -4.635480E-05 | -7.467890E-04 | -4.566600E-05 | 6.088160E-05 | -3.874010E-05 | 4.373450E-05 | 6.779330E-05 | -1.658980E-05 | -2.072350E-05 | -6.113870E-04 | -3.176680E-05 | -2.978350E-04 | -2.200980E-05 |
| x^2 y^2 | -4.842140E-05 | -2.098540E-04 | -6.606700E-05 | -8.197830E-04 | -1.990710E-05 | 3.477480E-05 | -2.694610E-05 | 1.075620E-04 | -3.927910E-05 | -4.669020E-06 | -8.701610E-06 | 2.912070E-04 | -2.478850E-05 | -2.548380E-04 | -1.678660E-05 |
| x^0 y^4 | -4.355060E-06 | -1.120900E-04 | -2.369290E-05 | -4.632530E-05 | -1.707640E-05 | -6.788690E-06 | 6.297240E-05 | 2.112780E-05 | 6.040660E-05 | 2.483570E-05 | -3.253880E-06 | -8.927610E-05 | -2.046120E-05 | -6.484470E-05 | -5.305800E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 5 | 0 | -5.1652319 | 14 | 0 | 0 | decenter first |
| 7 | 0 | -7.3557876 | 14 | 0 | 0 | decenter first |
| 9 | 0 | -5.17 | 14 | 0 | 0 | decenter first |
| 11 | 0 | -7.3612774 | 14 | 0 | 0 | decenter first |
| 13 | 0 | -3.2863009 | -28 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 18 | 0 | -5.1652319 | -14 | 0 | 0 | decenter first |
| 20 | 0 | -7.3557876 | -14 | 0 | 0 | decenter first |
| 22 | 0 | -5.16 | -14 | 0 | 0 | decenter first |
| 24 | 0 | -7.3612774 | -14 | 0 | 0 | decenter first |
| 26 | 0 | -4.6947156 | 28 | 0 | 0 | decenter first |
| 29 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 31 | 0 | -5.1652319 | 14 | 0 | 0 | decenter first |
| 33 | 0 | -7.3654905 | 14 | 0 | 0 | decenter first |
| 35 | 0 | -5.16 | 14 | 0 | 0 | decenter first |
| 37 | 0 | -7.3612774 | 14 | 0 | 0 | decenter first |
| 39 | 0 | -3.7557725 | -28 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.027 | printed | place of the image in the table |
| height_y1 | image height in y, mean of the two sides | position 1, fields (0, 26) and (0, -26) | 2.45 | mm | 0.19 | printed | image size and angle of view |
| height_x1 | image height in x | position 1, field (20, 0) | 1.9 | mm | 0.095 | printed | image size and angle of view |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |
| height_y2 | image height in y, mean of the two sides | position 2, fields (0, 18) and (0, -18) | 2.45 | mm | 0.2 | printed | image size and angle of view |
| height_x2 | image height in x | position 2, field (13.6, 0) | 1.9 | mm | 0.095 | printed | image size and angle of view |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.044 | printed | place of the image in the table |
| height_y3 | image height in y, mean of the two sides | position 3, fields (0, 9.2) and (0, -9.2) | 2.45 | mm | 0.12 | printed | image size and angle of view |
| height_x3 | image height in x | position 3, field (6.9, 0) | 1.9 | mm | 0.12 | printed | image size and angle of view |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- In the patent the light runs against its z axis. Here everything is turned by 180 degrees about
  x, so that it runs along z. This changes the sign of radii and of the coefficients with an even
  power of y.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.018 to 0.044 mm (rms diameter).
- Focal length: the patent prints none for this one. Traced with rays close to the middle ray it
  is 5.61 mm in x and 5.06 mm in y at the wide end, 15.04 and 15.16 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
