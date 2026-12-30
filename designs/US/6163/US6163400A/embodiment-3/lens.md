# Folded zoom lens from 4 blocks and plates with freeform mirrors, 2.8x

- lens: US6163400A/embodiment-3
- source: US6163400A
- example: Numerical Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 4.34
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
- Image: surface 47, plane.

| position | d12 | d23 | d36 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 3.79 | 2.82 | -2.81 | 1.3 | 32.8 | 21.2 | 27.3 |
| 2 | 1.47 | 6.18 | -3.85 | 1.4 | 18.1 | 11.1 | 14.6 |
| 3 | 0.61 | 8.68 | -5.49 | 2.0 | 12.2 | 7.4 | 9.8 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | air | stop, surface 1 in the patent |
| 2 | sphere | 10 | 6 | 1.49171 / 57.4 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.9291016 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 6.5817931 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -6.9291016 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 8.660254 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -11.861 | d12 | air | surface 7 in the patent |
| 13 | sphere | -12 | 6 | 1.49171 / 57.4 | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -6.9291016 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 6.5817931 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -6.9291016 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 5.1961524 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | 19.27 | d23 | air | surface 13 in the patent |
| 24 | sphere | -20 | 6 | 1.49171 / 57.4 | surface 14 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -6.9291016 | mirror | mirror inside the prism, surface 15 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 5.6585898 | mirror | mirror inside the prism, surface 16 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | -6.93 | mirror | mirror inside the prism, surface 17 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 5.6573193 | mirror | mirror inside the prism, surface 18 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | -5.1961524 | mirror | mirror inside the prism, surface 19 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | -30 | d36 | air | surface 20 in the patent |
| 37 | sphere | 30 | -6 | 1.49171 / 57.4 | surface 21 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | infinity | 6.9241016 | mirror | mirror inside the prism, surface 22 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | XY polynomial | infinity | -6.9282032 | mirror | mirror inside the prism, surface 23 in the patent |
| 42 | coordinate break |  | 0 |  |  |
| 43 | XY polynomial | infinity | 5.1980762 | mirror | mirror inside the prism, surface 24 in the patent |
| 44 | coordinate break |  | 0 |  |  |
| 45 | sphere | infinity | 4.5744606 | air | surface 25 in the patent |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 15 | surface 17 | surface 19 | surface 21 | surface 26 | surface 28 | surface 30 | surface 32 | surface 34 | surface 39 | surface 41 | surface 43 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0794168 | 0.0521955 | -0.0317773 | 0.0145464 | -0.034788 | 0.0171831 | -0.0252622 | 0.0470754 | -0.0227289 | -0.010093 | -0.0292386 | -0.0324542 | -0.0303638 | 0.0446377 | -0.00145813 | 0.0407594 |
| x^0 y^2 | -0.0218846 | 0.0322275 | -0.0388635 | 0.0435667 | -0.0296329 | 0.00938533 | 0.0171216 | 0.0306029 | -0.0105575 | 0.00145977 | -0.0274679 | -0.0134864 | -0.0246824 | 0.0310568 | 1.770620E-04 | 0.0318419 |
| x^2 y^1 | 3.293780E-04 | 0.00446186 | -0.00275734 | -6.128200E-04 | 7.154030E-05 | 0.00456851 | -0.00776674 | -7.071250E-04 | -0.00247862 | -0.00689431 | -9.369960E-04 | -0.00789441 | -2.920590E-04 | -0.00406985 | 0.0120078 | 5.688360E-04 |
| x^0 y^3 | 0.00101978 | -6.046550E-04 | -0.00167046 | 1.097770E-05 | -3.395860E-04 | -6.672420E-04 | -5.814090E-04 | -3.571020E-04 | 4.865610E-04 | 9.036050E-04 | 6.810140E-04 | 0.00107936 | -3.765150E-04 | 3.552580E-04 | -0.00206697 | 8.922270E-04 |
| x^4 y^0 | -0.00124868 | 2.644200E-04 | 2.737300E-04 | 2.796390E-04 | -2.386470E-05 | 4.283840E-04 | 0.00178778 | 1.108700E-04 | 9.472940E-05 | -3.693860E-04 | -5.111970E-05 | -4.443030E-04 | -1.283120E-05 | 2.914310E-04 | -0.00117152 | 4.407470E-05 |
| x^2 y^2 | -4.584480E-04 | 6.084760E-04 | 4.197630E-04 | 8.816040E-04 | -1.020180E-05 | 4.309070E-04 | 0.00248421 | 9.611670E-05 | -1.522850E-04 | -5.042960E-04 | -2.301470E-04 | 8.223860E-05 | -9.577740E-06 | 4.793420E-04 | 6.813560E-04 | 6.290170E-05 |
| x^0 y^4 | -4.696470E-05 | -1.150200E-04 | 3.743570E-04 | 1.922510E-05 | -3.997820E-05 | -6.956880E-05 | 2.374610E-04 | 4.102870E-05 | -1.881440E-05 | -2.881910E-05 | 6.068840E-05 | -2.017190E-04 | -2.799910E-05 | -3.602320E-06 | -5.309200E-04 | 1.041650E-04 |
| x^4 y^1 | 1.110770E-04 | -3.251600E-05 | -2.869230E-05 | -3.205200E-05 |  |  |  |  |  |  |  |  |  | -2.153620E-05 | -7.368810E-04 | 1.836100E-05 |
| x^2 y^3 | -6.441820E-05 | -4.076170E-05 | -1.041080E-05 | 9.017700E-05 |  |  |  |  |  |  |  |  |  | -7.977240E-06 | 5.041040E-04 | -1.439900E-06 |
| x^0 y^5 | -9.091980E-07 | -1.064390E-05 | 4.449600E-05 | 1.281870E-05 |  |  |  |  |  |  |  |  |  | -5.891830E-06 | 1.956370E-04 | 8.507620E-06 |
| x^6 y^0 | -3.030220E-05 | -9.373220E-06 | 5.575830E-07 | 4.491650E-06 |  |  |  |  |  |  |  |  |  | 1.038480E-05 | 1.118400E-04 | -1.086840E-06 |
| x^4 y^2 | -4.200290E-07 | -4.373650E-05 | -1.606030E-05 | -3.519080E-05 |  |  |  |  |  |  |  |  |  | -7.898910E-06 | 1.172980E-04 | 1.261290E-07 |
| x^2 y^4 | 2.725870E-05 | 5.344380E-06 | 1.271220E-05 | -4.147010E-06 |  |  |  |  |  |  |  |  |  | -5.255750E-06 | 6.787370E-04 | 2.191150E-06 |
| x^0 y^6 | 4.049300E-06 | 6.182080E-06 | -9.689580E-06 | 1.317650E-06 |  |  |  |  |  |  |  |  |  | 2.474860E-06 | 1.505230E-04 | 1.059810E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 5 | 0 | -4.001556 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -3.8 | 0 | 0 | 0 | decenter first |
| 9 | 0 | -4.001556 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -5 | 30 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 30 | 0 | 0 | decenter first |
| 16 | 0 | 4.001556 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 3.8 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 4.001556 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 3 | -30 | 0 | 0 | decenter first |
| 25 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 27 | 0 | -4.001556 | 15 | 0 | 0 | decenter first |
| 29 | 0 | -5.6573193 | 15 | 0 | 0 | decenter first |
| 31 | 0 | -4 | 15 | 0 | 0 | decenter first |
| 33 | 0 | -5.6585898 | 15 | 0 | 0 | decenter first |
| 35 | 0 | -3 | -30 | 0 | 0 | decenter first |
| 38 | 0 | 0 | 30 | 0 | 0 | decenter first |
| 40 | 0 | -3.9928958 | 0 | 0 | 0 | decenter first |
| 42 | 0 | -4 | 0 | 0 | 0 | decenter first |
| 44 | 0 | -3.0033321 | 30 | 0 | 0 | decenter first |
| 46 | 0 | 0.0031982 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y1 | image height in y, mean of the two sides | position 1, fields (0, 27.3) and (0, -27.3) | 1.88 | mm | 0.12 | printed | image size and angle of view |
| height_x1 | image height in x | position 1, field (21.2, 0) | 1.41 | mm | 0.07 | printed | image size and angle of view |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y2 | image height in y, mean of the two sides | position 2, fields (0, 14.6) and (0, -14.6) | 1.88 | mm | 0.094 | printed | image size and angle of view |
| height_x2 | image height in x | position 2, field (11.1, 0) | 1.41 | mm | 0.096 | printed | image size and angle of view |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y3 | image height in y, mean of the two sides | position 3, fields (0, 9.8) and (0, -9.8) | 1.88 | mm | 0.094 | printed | image size and angle of view |
| height_x3 | image height in x | position 3, field (7.4, 0) | 1.41 | mm | 0.07 | printed | image size and angle of view |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: the angle of surface 25 is printed as -30. With -60 the middle ray meets the middle of
  the next surfaces and all positions are sharp.
- Misprint: the steps of the zoom are printed at half their size, both the changes of the places
  and the spaces D7, D13 and D20. Twice the printed steps gives sharp pictures of the printed size
  in all three positions.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.006 to 0.017 mm (rms diameter).
- Focal length: the patent prints none for this one. Traced with rays close to the middle ray it
  is 4.34 mm in x and 4.66 mm in y at the wide end, 11.09 and 11.64 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
