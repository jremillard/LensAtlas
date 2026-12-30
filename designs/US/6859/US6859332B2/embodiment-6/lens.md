# Zoom lens with a deformable mirror that corrects the focus, 4.6 to 13.16 mm, embodiment 6

- lens: US6859332B2/embodiment-6
- source: US6859332B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. Behind the first lens a thin mirror folds the light by
90 degrees. Electrodes bend the mirror, and this keeps the picture sharp while other lenses move
for the zoom, and also when the object comes as near as 300 mm. A bent mirror that is hit at a
slant makes errors of its own, so the lenses are shifted a little to the side to cancel them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After the mirror the light runs the other way, so distances and radii change their sign. The
  material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K = 0 is a sphere.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i
  y^j. In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²),
  C15 (y⁴), C17 (x⁴y), C19 (x²y³), C21 (y⁵).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y.
  Its thickness follows the new z axis.
- The mirror changes its shape, C4 and so on, and its place at every position. The columns y6 and
  d6 are its shifts along its own y and z (Y and Z in the patent). "-y6" is the same number with
  the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Aperture: see the table.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

| position | object distance | d6 | y6 | d7 | d12 | d20 | d22 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | C17 | C19 | C21 | F-number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 0.0049 | 0.455 | -0.0049 | -14.654 | -1.5 | -2.4 | -4.091000E-04 | -2.390000E-04 | -1.662000E-05 | -8.200000E-06 | 8.239000E-08 | 1.091000E-06 | -1.816000E-07 | -4.761000E-07 | 2.695000E-07 | -2.295000E-08 | 2.4 |
| 2 | infinity | 0.0024 | 0.406 | -0.0024 | -8.029 | -1.891 | -8.638 | -1.808000E-04 | -1.020000E-04 | -1.127000E-05 | -5.460000E-06 | -1.932000E-06 | -2.150000E-06 | -2.918000E-07 | -4.224000E-07 | -1.315000E-07 | 6.685000E-08 | not given |
| 3 | infinity | 0.001 | 0.02 | -0.001 | -1.8 | -7.884 | -8.876 | -1.002000E-04 | -5.129000E-05 | -5.904000E-06 | -1.364000E-06 | 1.775000E-06 | 1.289000E-06 | 5.349000E-07 | 1.575000E-07 | 1.309000E-07 | 5.300000E-08 | 4.9 |
| 4 | 300 | 0.0086 | 0.469 | -0.0086 | -14.654 | -1.5 | -2.4 | -7.167000E-04 | -3.996000E-04 | -2.363000E-05 | -1.379000E-05 | 5.142000E-07 | 1.942000E-06 | -4.828000E-07 | -7.404000E-07 | 4.519000E-07 | -6.352000E-08 | 2.4 |
| 5 | 300 | 0.0063 | 0.551 | -0.0063 | -8.029 | -1.891 | -8.638 | -4.956000E-04 | -2.715000E-04 | -2.670000E-05 | -1.452000E-05 | -2.677000E-06 | -1.561000E-06 | -8.033000E-07 | -4.457000E-07 | 4.466000E-07 | 4.578000E-08 | not given |
| 6 | 300 | 0.0048 | 0.343 | -0.0048 | -1.8 | -7.884 | -8.876 | -4.179000E-04 | -2.224000E-04 | -2.320000E-05 | -1.022000E-05 | 1.655000E-06 | 4.270000E-07 | 1.058000E-06 | 2.891000E-07 | 2.393000E-07 | 2.184000E-07 | 4.9 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | XY polynomial | -30.261 | 1.5 | 1.8211 / 24.1 | surface 2 in the patent |
| 3 | even asphere | 7.691 | -1.5 | air | surface 3 in the patent |
| 4 | sphere | infinity | 7.6 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | coordinate break |  | d6 |  |  |
| 7 | XY polynomial | infinity | d7 | mirror | deformable mirror, surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | coordinate break |  | -5.59 |  |  |
| 10 | sphere | -31.358 | -2.5 | 1.8467 / 23.8 | surface 9 in the patent |
| 11 | sphere | 13.454 | -1.1 | 1.801 / 35 | surface 10 in the patent |
| 12 | sphere | -51.801 | d12 | air | surface 11 in the patent |
| 13 | sphere | infinity | -0.3 | air | stop, surface 12 in the patent |
| 14 | even asphere | -10.908 | -2.51 | 1.7433 / 49.3 | surface 13 in the patent |
| 15 | even asphere | -19.683 | -0.31 | air | surface 14 in the patent |
| 16 | sphere | -7.616 | -4 | 1.497 / 81.6 | surface 15 in the patent |
| 17 | sphere | 19.548 | -1.28 | air | surface 16 in the patent |
| 18 | sphere | -21.997 | -2.6 | 1.497 / 81.6 | surface 17 in the patent |
| 19 | sphere | 5.421 | -1 | 1.8211 / 24.1 | surface 18 in the patent |
| 20 | even asphere | -10.363 | d20 | air | surface 19 in the patent |
| 21 | sphere | -16.284 | -1 | 1.7725 / 49.6 | surface 20 in the patent |
| 22 | sphere | -7.855 | d22 | air | surface 21 in the patent |
| 23 | XY polynomial | -8.248 | -3.07 | 1.5831 / 59.4 | surface 22 in the patent |
| 24 | even asphere | 11.187 | -1 | air | surface 23 in the patent |
| 25 | sphere | infinity | -1 | 1.5477 / 62.8 | surface 24 in the patent |
| 26 | sphere | infinity | -0.5 | air | surface 25 in the patent |
| 27 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 26 in the patent |
| 28 | sphere | infinity | -0.5 | air | surface 27 in the patent |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.915400E-04 | 3.101900E-07 | -2.313300E-07 | 4.949400E-09 |
| 14 | 0 | 5.948100E-06 | 8.620700E-07 | 8.904800E-08 | 6.095600E-10 |
| 15 | 0 | -1.385300E-04 | -2.374000E-07 | 1.613800E-07 | -1.125000E-09 |
| 20 | 0 | -8.717700E-04 | -1.171600E-05 | -3.497100E-06 | 3.219500E-07 |
| 24 | 0 | -8.564100E-04 | 4.005700E-05 | -2.035700E-06 | 4.633500E-08 |

| term | surface 2 | surface 7 | surface 23 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.0020354 | C4 | 0.013618 |
| x^0 y^2 | -0.0020052 | C6 | 0.01406 |
| x^2 y^1 | -1.438500E-05 | C8 | -1.438300E-04 |
| x^0 y^3 | 3.040600E-05 | C10 | -1.918700E-04 |
| x^4 y^0 |  | C11 |  |
| x^2 y^2 |  | C13 |  |
| x^0 y^4 |  | C15 |  |
| x^4 y^1 |  | C17 |  |
| x^2 y^3 |  | C19 |  |
| x^0 y^5 |  | C21 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 6 | 0 | y6 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -y6 | 0 | 0 | 0 | tilts first |
| 9 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.6 | mm | 0.06 | printed | embodiment 6 in text.md |
| f_3 | focal length (absolute value) | position 3 | 13.16 | mm | 0.08 | printed | embodiment 6 in text.md |
| f_G2 | focal length of the group from surface 14 to 20 (absolute value) | alone in air | 12.02 | mm | 0.05 | printed | table of the conditions in text.md |

## Printed but not compared

- The shapes of the mirror at the limits of its travel (far point margin and near point margin),
  given for the autofocus.
- The values of the conditions.
- The curves of the aberrations in the drawings.

## Notes

- Positions 1 to 3: wide end, middle and long end with the object far away. Positions 4 to 6: the
  same with the object 300 mm away. The patent does not say from where this distance counts;
  surface 1 is taken.
- Aperture: the patent prints the F-number of the two ends only.
- Field: the patent does not give the size of the picture for this lens.
- Signs: the patent does not say clearly which way the angles and shifts count after the mirror.
  All combinations were tried with rays in embodiment 1. This one is the sharpest, and it is as
  sharp in the other embodiments.
- A4 of ASP[1]: the text prints +3.9154 x 10^-4. With a minus sign, as in all other embodiments,
  the picture is much sharper at all positions.
- C8 of the mirror at position 3: the text prints -0.5904 x 10^-4, read as 10^-5. C10 at position
  6: the text prints +0.1022 x 10^-4, read as negative. Both fit their neighbors better.
- Distance behind surface 16 in the patent: the table prints 1.26. With 1.28 the second group has
  the printed focal length, 12.02 mm (with 1.26 it is 12.05), and all six positions are sharp
  (0.002 instead of 0.016 to 0.027 mm). A radius of -19.348 instead of -19.548 of the same surface
  would do nearly as well, so the choice is not certain.
- Check: rays were traced through this lens at every position with the full aperture. In the
  middle of the picture they meet within 0.0021, 0.0013, 0.0016, 0.0025, 0.0019, 0.0028 mm, root
  mean square, and at points about 1.4 mm to the side and 1 mm up and down within 0.0035, 0.0027,
  0.0028, 0.0049, 0.0040, 0.0046 mm. The middle position was taken with an F-number between the
  two ends.
