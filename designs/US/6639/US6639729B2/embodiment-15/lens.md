# Folded zoom lens with freeform mirrors, 2.0x

- lens: US6639729B2/embodiment-15
- source: US6639729B2
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 9.77
- half_field_deg: 17.3
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small video camera. The light goes through blocks of glass, or past mirrors in
air, with curved mirrors that are tilted and have no axis of symmetry, only a plane. The blocks
move along one direction to zoom. By Canon, from the patent "Reflecting type of zoom lens".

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
- Image: surface 29, plane.

| position | d10 | d19 | d28 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | -13.58 | 10.34 | -4.85 | 2.0 | 17.3 | 10.6 | 14.0 |
| 2 | -7.92 | 8.22 | -8.39 | 3.0 | 13.2 | 8.0 | 10.6 |
| 3 | -2 | 9.55 | -15.64 | 4.0 | 8.8 | 5.3 | 7.1 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 6 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.4759825 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 6 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -5.2976856 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | d10 | air | surface 6 in the patent |
| 11 | sphere | infinity | -6 | 1.51633 / 64.15 | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 9.4759825 | mirror | mirror inside the prism, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | -6 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 5.2976856 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | d19 | air | surface 11 in the patent |
| 20 | sphere | infinity | 6 | 1.51633 / 64.15 | surface 12 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | -9.4759825 | mirror | mirror inside the prism, surface 13 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity | 6 | mirror | mirror inside the prism, surface 14 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -5.2976856 | mirror | mirror inside the prism, surface 15 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | d28 | air | surface 16 in the patent |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 8 | surface 13 | surface 17 | surface 22 | surface 26 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0122676 | -0.0146379 | -0.00214999 | 0.00642478 | -0.00835258 | 0.00412905 |
| x^0 y^2 | -0.00993659 | -0.01 | -0.00197738 | 0.00480326 | -0.00679637 | 0.00398146 |
| x^2 y^1 | -0.00144539 | -3.691040E-04 | -6.088010E-05 | -7.012460E-05 | -1.212310E-04 | -8.047870E-04 |
| x^0 y^3 | 7.213980E-06 | 8.614570E-05 | -5.952810E-05 | -2.109290E-05 | -1.317160E-05 | -8.150220E-05 |
| x^4 y^0 | 5.245800E-05 | 7.119880E-06 | -6.273300E-06 | -1.373350E-06 | -1.632410E-07 | -3.931880E-05 |
| x^2 y^2 | -7.244670E-05 | -2.216260E-05 | -3.037040E-05 | 7.923010E-07 | 5.400940E-06 | -3.526170E-07 |
| x^0 y^4 | 1.482300E-05 | 9.823080E-05 | 1.160190E-05 | -4.893100E-06 | -2.472650E-06 | 2.788360E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 5 | 0 | -5.0414042 | 28 | 0 | 0 | decenter first |
| 7 | 0 | -8.89 | 28 | 0 | 0 | decenter first |
| 9 | 0 | -2.8168294 | -28 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 14 | 0 | -5.0414042 | -28 | 0 | 0 | decenter first |
| 16 | 0 | -8.89 | -28 | 0 | 0 | decenter first |
| 18 | 0 | -2.8168294 | 28 | 0 | 0 | decenter first |
| 21 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 23 | 0 | -5.0414042 | 28 | 0 | 0 | decenter first |
| 25 | 0 | -8.89 | 28 | 0 | 0 | decenter first |
| 27 | 0 | -2.8168294 | -28 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y1 | image height in y, mean of the two sides | position 1, fields (0, 14) and (0, -14) | 2.4 | mm | 0.12 | printed | image size and angle of view |
| height_x1 | image height in x | position 1, field (10.6, 0) | 1.8 | mm | 0.09 | printed | image size and angle of view |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y2 | image height in y, mean of the two sides | position 2, fields (0, 10.6) and (0, -10.6) | 2.4 | mm | 0.12 | printed | image size and angle of view |
| height_x2 | image height in x | position 2, field (8, 0) | 1.8 | mm | 0.09 | printed | image size and angle of view |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y3 | image height in y, mean of the two sides | position 3, fields (0, 7.1) and (0, -7.1) | 2.4 | mm | 0.12 | printed | image size and angle of view |
| height_x3 | image height in x | position 3, field (5.3, 0) | 1.8 | mm | 0.09 | printed | image size and angle of view |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: C21 of surface 3 is printed as -1.44539E-04. With -1.44539E-03 all positions are
  sharp, with the printed number none is.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.013 to 0.042 mm (rms diameter).
- Focal length: the patent prints none for this one. Traced with rays close to the middle ray it
  is 9.77 mm in x and 9.62 mm in y at the wide end, 19.39 and 19.22 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
