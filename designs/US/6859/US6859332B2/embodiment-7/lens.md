# Zoom lens with a deformable mirror that corrects the focus, 4.42 mm, wide end, embodiment 7

- lens: US6859332B2/embodiment-7
- source: US6859332B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 2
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
  C15 (y⁴).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y.
  Its thickness follows the new z axis.
- The mirror changes its shape, C4 and so on, and its place at every position. The columns y10 and
  d10 are its shifts along its own y and z (Y and Z in the patent). "-y10" is the same number with
  the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Aperture: see the table.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 32, plane.

| position | object distance | d10 | y10 | d11 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 0.0017 | 0.077 | -0.0017 | -1.372000E-04 | -7.106000E-05 | -4.083000E-06 | -4.233000E-07 | -2.105000E-07 | -1.043000E-07 | 7.041000E-08 | 2.8 |
| 2 | 300 | 0.0045 | 0.264 | -0.0045 | -3.586000E-04 | -1.854000E-04 | -1.066000E-05 | -4.065000E-06 | -5.868000E-07 | -5.517000E-07 | -1.353000E-07 | 2.8 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | sphere | 261.185 | 2.21 | 1.8467 / 23.8 | surface 2 in the patent |
| 3 | sphere | 10.923 | 1.97 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -34.12 | 2.37 | 1.5831 / 59.4 | surface 4 in the patent |
| 6 | even asphere | 14.084 | -2.37 | air | surface 5 in the patent |
| 7 | coordinate break |  | -4.18 |  |  |
| 8 | sphere | infinity | 13.19 | air | surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | coordinate break |  | d10 |  |  |
| 11 | XY polynomial | infinity | d11 | mirror | deformable mirror, surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | coordinate break |  | -5.8 |  |  |
| 14 | sphere | -14.661 | -1.42 | 1.7288 / 27.8 | surface 11 in the patent |
| 15 | sphere | -8.756 | -2.94 | 1.8467 / 23.8 | surface 12 in the patent |
| 16 | even asphere | -18.427 | -22.79 | air | surface 13 in the patent |
| 17 | sphere | infinity | -1.5 | air | stop, surface 14 in the patent |
| 18 | even asphere | -12.302 | -3.77 | 1.7433 / 49.3 | surface 15 in the patent |
| 19 | sphere | 177.694 | -3.23 | air | surface 16 in the patent |
| 20 | sphere | -13.597 | -2.33 | 1.651 / 56.1 | surface 17 in the patent |
| 21 | sphere | 11.091 | -2.5 | 1.8064 / 28.8 | surface 18 in the patent |
| 22 | sphere | -7.052 | -2.08 | air | surface 19 in the patent |
| 23 | sphere | -15.361 | -9.59 | 1.651 / 56.1 | surface 20 in the patent |
| 24 | sphere | 11.889 | -0.89 | 1.801 / 35 | surface 21 in the patent |
| 25 | sphere | -163.462 | -2 | air | surface 22 in the patent |
| 26 | sphere | -13.525 | -2.16 | 1.5831 / 59.4 | surface 23 in the patent |
| 27 | even asphere | 23.815 | -2 | air | surface 24 in the patent |
| 28 | sphere | infinity | -1 | 1.5477 / 62.8 | surface 25 in the patent |
| 29 | sphere | infinity | -0.5 | air | surface 26 in the patent |
| 30 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 27 in the patent |
| 31 | sphere | infinity | -0.5 | air | surface 28 in the patent |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -3.5257 | -1.990100E-04 | 2.138700E-06 | -1.116900E-07 | 3.415100E-09 |
| 16 | 0 | -8.121600E-05 | -1.454200E-07 | -5.596800E-09 | -5.715800E-12 |
| 18 | -1.1544 | -4.102700E-05 | -2.436200E-07 | 5.506200E-09 | -1.860400E-10 |
| 27 | 29.908 | -6.613400E-04 | -1.561300E-05 | 1.449900E-06 | -9.615300E-08 |

| term | surface 11 |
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
| 4 | 0 | 0.009 | -0.19 | 0 | 0 | decenter first |
| 7 | 0 | -0.009 | 0.19 | 0 | 0 | tilts first |
| 9 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 10 | 0 | y10 | 0 | 0 | 0 | decenter first |
| 12 | 0 | -y10 | 0 | 0 | 0 | tilts first |
| 13 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.42 | mm | 0.12 | printed | embodiment 7 in text.md |
| f_G2 | focal length of the group from surface 18 to 22 (absolute value) | alone in air | 23.8 | mm | 0.1 | printed | table of the conditions in text.md |

## Printed but not compared

- The shapes of the mirror at the limits of its travel (far point margin and near point margin),
  given for the autofocus.
- The values of the conditions.
- The curves of the aberrations in the drawings.

## Notes

- Position 1: the wide end with the object far away. Position 2: the same with the object 300 mm
  away. The patent does not say from where this distance counts; surface 1 is taken.
- Field: the patent does not give the size of the picture for this lens.
- Signs: the patent does not say clearly which way the angles and shifts count after the mirror.
  All combinations were tried with rays in embodiment 1. This one is the sharpest, and it is as
  sharp in the other embodiments.
- Distance from the plane of reference surface 1 to the mirror: the table prints 11.19. With 13.19
  the focal length is 4.41 mm (printed 4.42) and the picture is nearly sharp; with 11.19 the focal
  length is 4.49 mm and the light misses by 0.14 mm. The distance behind the mirror, 5.80, could
  be the wrong one instead (7.80).
- The light still meets only within 0.009 mm, a little out of focus. A small misprint may be left
  in the table.
- The patent prints the distances of this embodiment only for the wide end. The other two zoom
  positions, up to 13.26 mm, are missing.
- Check: rays were traced through this lens at every position with the full aperture. In the
  middle of the picture they meet within 0.0087, 0.0087 mm, root mean square, and at points about
  1.4 mm to the side and 1 mm up and down within 0.0094, 0.0099 mm.
