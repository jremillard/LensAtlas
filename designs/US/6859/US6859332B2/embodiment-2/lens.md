# Zoom lens with a deformable mirror that corrects the focus, 4.43 to 8.86 mm, embodiment 2

- lens: US6859332B2/embodiment-2
- source: US6859332B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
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
- The mirror changes its shape, C4 and so on, and its place at every position. The columns y11 and
  d11 are its shifts along its own y and z (Y and Z in the patent). "-y11" is the same number with
  the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Aperture: see the table.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 35, plane.

| position | object distance | d11 | y11 | d12 | d17 | d24 | d28 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 0.0037 | 0.332 | -0.0037 | -10.859 | -2.331 | -3.923 | -2.668000E-04 | -1.361000E-04 | -1.207000E-05 | -6.540000E-06 | -2.849000E-06 | -1.837000E-06 | -7.730000E-07 | 2.8 |
| 2 | infinity | 0.0019 | 0.309 | -0.0019 | -6.509 | -7.713 | -2.892 | -1.821000E-04 | -9.046000E-05 | -5.077000E-06 | -3.129000E-06 | 2.341000E-06 | 2.429000E-06 | 2.457000E-07 | not given |
| 3 | infinity | 0.0011 | 0.377 | -0.0011 | -2 | -13.116 | -2 | -1.023000E-04 | -5.153000E-05 | -4.541000E-06 | -2.446000E-06 | 8.283000E-07 | 1.320000E-07 | -5.556000E-08 | 4.7 |
| 4 | 180 | 0.0088 | 0.307 | -0.0088 | -10.859 | -2.331 | -3.923 | -6.616000E-04 | -3.392000E-04 | -2.539000E-05 | -1.452000E-05 | -4.785000E-06 | -4.000000E-06 | -1.423000E-06 | 2.8 |
| 5 | 180 | 0.0071 | 0.344 | -0.0071 | -6.509 | -7.713 | -2.892 | -5.798000E-04 | -2.960000E-04 | -2.267000E-05 | -1.320000E-05 | -1.303000E-07 | -4.138000E-07 | -5.619000E-07 | not given |
| 6 | 180 | 0.0063 | 0.4 | -0.0063 | -2 | -13.116 | -2 | -5.067000E-04 | -2.623000E-04 | -2.643000E-05 | -1.392000E-05 | -1.234000E-06 | -2.346000E-06 | -7.517000E-07 | 4.7 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -86.524 | 2 | 1.8147 / 37 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | 5.536 | 0 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | coordinate break |  | -2 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 9.06 | air | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | coordinate break |  | d11 |  |  |
| 12 | XY polynomial | infinity | d12 | mirror | deformable mirror, surface 6 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | coordinate break |  | -5.5 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | -64.435 | -2.5 | 1.8467 / 23.8 | surface 9 in the patent |
| 17 | sphere | 60.009 | d17 | air | surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -1 | air | stop, surface 11 in the patent |
| 20 | even asphere | -6.541 | -2 | 1.7433 / 49.3 | surface 12 in the patent |
| 21 | sphere | -24.009 | -2.7 | air | surface 13 in the patent |
| 22 | sphere | -13.36 | -2.5 | 1.497 / 81.6 | surface 14 in the patent |
| 23 | sphere | 4.863 | -1.98 | 1.8052 / 25.4 | surface 15 in the patent |
| 24 | even asphere | -12.966 | d24 | air | surface 16 in the patent |
| 25 | sphere | 8.109 | -1.29 | 1.7859 / 44.2 | surface 17 in the patent |
| 26 | sphere | 14.573 | -1.12 | air | surface 18 in the patent |
| 27 | sphere | -9.213 | -3.29 | 1.5831 / 59.4 | surface 19 in the patent |
| 28 | even asphere | 10.467 | d28 | air | surface 20 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | -1 | 1.5477 / 62.8 | surface 21 in the patent |
| 31 | sphere | infinity | -0.5 | air | surface 22 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 23 in the patent |
| 34 | sphere | infinity | -0.5 | air | surface 24 in the patent |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.037800E-04 | -7.138100E-06 | -5.267000E-07 | -2.153400E-10 |
| 20 | -1.1917 | -5.108700E-04 | -5.867700E-06 | -8.989000E-09 | -5.588800E-09 |
| 24 | 0 | -0.0012692 | -4.640700E-05 | 1.249600E-06 | -1.623900E-07 |
| 28 | 1.8389 | -8.506800E-04 | 3.437800E-06 | -2.747700E-07 | 3.493100E-09 |

| term | surface 12 |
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
| 2 | 0 | 0.443 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 0.737 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -0.737 | 0 | 0 | tilts first |
| 7 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -0.443 | 0 | 0 | 0 | tilts first |
| 10 | 0 | 0.207 | -44.679 | 0 | 0 | decenter first |
| 11 | 0 | y11 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -y11 | 0 | 0 | 0 | tilts first |
| 14 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 15 | 0 | 0.081 | 0 | 0 | 0 | decenter first |
| 18 | 0 | -0.166 | 0 | 0 | 0 | decenter first |
| 29 | 0 | 0.085 | 0 | 0 | 0 | decenter first |
| 32 | 0 | -0.142 | 0.603 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.43 | mm | 0.06 | printed | embodiment 2 in text.md |
| f_3 | focal length (absolute value) | position 3 | 8.86 | mm | 0.05 | printed | embodiment 2 in text.md |
| f_G2 | focal length of the group from surface 20 to 24 (absolute value) | alone in air | 16.87 | mm | 0.07 | printed | table of the conditions in text.md |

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
- C6 of the mirror at position 4: the text prints +0.3392 x 10^-3, all others of the row are
  negative. With the minus sign the light is sharp (0.001 instead of 0.03 mm).
- A8 of ASP[3]: the text prints +1.2496 x 10^-6. The sign was turned: embodiment 1, nearly the
  same lens, has a minus, and the picture gets sharper at all positions.
- D3 at the middle position: the table prints 2.692. The three moving distances add up to 17.11 mm
  at the two ends, but to 16.91 mm in the middle. With 2.892 the sum is right and the picture is
  sharp (0.001 instead of 0.02 mm).
- Radius of surface 14 in the patent: the table prints 13.460. With 13.360 the second group has
  the printed focal length (16.86 for 16.87 mm; with 13.460 it is 16.93) and all six positions are
  sharp (0.001 instead of 0.009 mm). Of all single wrong digits this one fits best, but a distance
  of 2.52 instead of 2.50 behind this surface would do nearly as well.
- Check: rays were traced through this lens at every position with the full aperture. In the
  middle of the picture they meet within 0.0011, 0.0009, 0.0010, 0.0014, 0.0010, 0.0010 mm, root
  mean square, and at points about 1.4 mm to the side and 1 mm up and down within 0.0016, 0.0014,
  0.0016, 0.0026, 0.0020, 0.0018 mm. The middle position was taken with an F-number between the
  two ends.
