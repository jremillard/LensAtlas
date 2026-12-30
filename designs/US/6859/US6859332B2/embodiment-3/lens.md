# Zoom lens with a deformable mirror that corrects the focus, 4.43 to 13.31 mm, embodiment 3

- lens: US6859332B2/embodiment-3
- source: US6859332B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. Behind the first lens a thin mirror folds the light by
90 degrees. Electrodes bend the mirror, and this keeps the picture sharp while other lenses move
for the zoom, and also when the object comes as near as 180 mm. A bent mirror that is hit at a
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
  C15 (y⁴).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y.
  Its thickness follows the new z axis.
- The mirror changes its shape, C4 and so on, and its place at every position. The columns y8 and
  d8 are its shifts along its own y and z (Y and Z in the patent). "-y8" is the same number with
  the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Aperture: see the table.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 33, plane.

| position | object distance | d8 | y8 | d9 | d15 | d22 | d24 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 0.0054 | -0.038 | -0.0054 | -15.417 | -2.366 | -2.105 | -2.886000E-04 | -1.440000E-04 | -2.865000E-06 | 3.788000E-07 | 1.072000E-06 | 1.514000E-06 | 4.045000E-07 | 2.4 |
| 2 | infinity | 0.0028 | -0.084 | -0.0028 | -8.809 | -2.012 | -9.071 | -1.091000E-04 | -5.500000E-05 | -2.772000E-06 | 4.124000E-07 | -1.510000E-06 | 8.893000E-07 | -1.298000E-07 | not given |
| 3 | infinity | 0.0007 | -0.272 | -0.0007 | -2 | -8.716 | -9.176 | -5.917000E-05 | -2.951000E-05 | -2.413000E-07 | 2.948000E-07 | 1.329000E-06 | 1.528000E-06 | 3.634000E-07 | 5.1 |
| 4 | 180 | 0.0153 | 0.305 | -0.0153 | -15.417 | -2.366 | -2.105 | -7.463000E-04 | -3.835000E-04 | -1.906000E-05 | -9.620000E-06 | -7.490000E-07 | -1.072000E-06 | -3.002000E-07 | 2.4 |
| 5 | 180 | 0.0129 | 0.496 | -0.0129 | -8.809 | -2.012 | -9.071 | -5.800000E-04 | -3.045000E-04 | -2.606000E-05 | -1.372000E-05 | -3.219000E-06 | -3.274000E-06 | -1.022000E-06 | not given |
| 6 | 180 | 0.0104 | 0.554 | -0.0104 | -2 | -8.716 | -9.176 | -5.376000E-04 | -2.849000E-04 | -2.400000E-05 | -1.271000E-05 | 6.655000E-07 | -3.317000E-07 | 2.492000E-07 | 5.1 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -480.678 | 2 | 1.8467 / 23.8 | surface 2 in the patent |
| 4 | even asphere | 6.365 | -2 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 9.01 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | coordinate break |  | d8 |  |  |
| 9 | XY polynomial | infinity | d9 | mirror | deformable mirror, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | coordinate break |  | -5 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -33.245 | -1.2 | 1.7725 / 49.6 | surface 9 in the patent |
| 14 | sphere | -10.904 | -2 | 1.8467 / 23.8 | surface 10 in the patent |
| 15 | sphere | -49.354 | d15 | air | surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | even asphere | -7.434 | -3.89 | 1.7433 / 49.3 | surface 12 in the patent |
| 18 | even asphere | -33.739 | -1.55 | air | surface 13 in the patent |
| 19 | sphere | infinity | -0.64 | air | stop, surface 14 in the patent |
| 20 | sphere | -9.438 | -3.26 | 1.618 / 63.3 | surface 15 in the patent |
| 21 | sphere | 4.775 | -1.25 | 1.8467 / 23.8 | surface 16 in the patent |
| 22 | even asphere | -10.371 | d22 | air | surface 17 in the patent |
| 23 | sphere | -14.561 | -1 | 1.7725 / 49.6 | surface 18 in the patent |
| 24 | sphere | -7.788 | d24 | air | surface 19 in the patent |
| 25 | even asphere | -17.565 | -2.75 | 1.5831 / 59.4 | surface 20 in the patent |
| 26 | even asphere | 7.551 | -1 | air | surface 21 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | -1 | 1.5477 / 62.8 | surface 22 in the patent |
| 29 | sphere | infinity | -0.5 | air | surface 23 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 24 in the patent |
| 32 | sphere | infinity | -0.5 | air | surface 25 in the patent |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.530000E-04 | -9.185400E-06 | 9.647600E-08 | -6.918400E-09 |
| 17 | 0 | 2.281500E-05 | -1.702900E-07 | -1.523100E-08 | 1.290200E-09 |
| 18 | 0 | -9.809100E-05 | -2.289800E-06 | 1.017600E-07 | 2.360300E-09 |
| 22 | 0 | -0.0010165 | 1.574400E-06 | -6.462700E-06 | 5.907300E-07 |
| 25 | 14.245 | 0.0012595 | -4.132100E-05 | 3.829400E-06 | -1.299300E-07 |
| 26 | -1.1203 | 4.096600E-04 | -6.660200E-05 | 4.901700E-06 | -1.739000E-07 |

| term | surface 9 |
|---|---|
| K | 0 |
| x^2 y^0 | C4 |
| x^0 y^2 | C6 |
| x^2 y^1 | C8 |
| x^0 y^3 | C10 |
| x^4 y^0 | C11 |
| x^2 y^2 | C13 |
| x^0 y^4 | C15 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.022 | 0.018 | 0 | 0 | decenter first |
| 5 | 0 | -0.022 | -0.018 | 0 | 0 | tilts first |
| 7 | 0 | 0.034 | -45.065 | 0 | 0 | decenter first |
| 8 | 0 | y8 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -y8 | 0 | 0 | 0 | tilts first |
| 11 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 12 | 0 | -0.034 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.014 | 0 | 0 | 0 | decenter first |
| 27 | 0 | 0.02 | 0 | 0 | 0 | decenter first |
| 30 | 0 | -0.072 | 0.67 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.43 | mm | 0.06 | printed | embodiment 3 in text.md |
| f_3 | focal length (absolute value) | position 3 | 13.31 | mm | 0.08 | printed | embodiment 3 in text.md |
| f_G2 | focal length of the group from surface 17 to 22 (absolute value) | alone in air | 12.15 | mm | 0.05 | printed | table of the conditions in text.md |

## Printed but not compared

- The shapes of the mirror at the limits of its travel (far point margin and near point margin),
  given for the autofocus.
- The values of the conditions.
- The curves of the aberrations in the drawings.

## Notes

- Positions 1 to 3: wide end, middle and long end with the object far away. Positions 4 to 6: the
  same with the object 180 mm away. The patent does not say from where this distance counts;
  surface 1 is taken.
- Aperture: the patent prints the F-number of the two ends only.
- Field: the patent does not give the size of the picture for this lens.
- Signs: the patent does not say clearly which way the angles and shifts count after the mirror.
  All combinations were tried with rays in embodiment 1. This one is the sharpest, and it is as
  sharp in the other embodiments.
- C4 of the mirror at position 1: the text prints +0.2886 x 10^-3, all others of the row are
  negative; read with a minus sign (0.0014 instead of 0.014 mm). C8 at position 6: the text prints
  +0.2400 x 10^-3; with -0.2400 x 10^-4 it fits its neighbors and the light is sharp (0.003
  instead of 0.05 mm).
- Check: rays were traced through this lens at every position with the full aperture. In the
  middle of the picture they meet within 0.0014, 0.0016, 0.0016, 0.0018, 0.0017, 0.0027 mm, root
  mean square, and at points about 1.4 mm to the side and 1 mm up and down within 0.0019, 0.0017,
  0.0017, 0.0034, 0.0032, 0.0058 mm. The middle position was taken with an F-number between the
  two ends.
