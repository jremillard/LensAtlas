# Zoom lens with a deformable mirror that corrects the focus, 4.42 to 8.85 mm, embodiment 1

- lens: US6859332B2/embodiment-1
- source: US6859332B2
- example: Embodiment 1, in text.md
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
- The mirror changes its shape, C4 and so on, and its place at every position. The columns y8 and
  d8 are its shifts along its own y and z (Y and Z in the patent). "-y8" is the same number with
  the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Aperture: see the table.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 32, plane.

| position | object distance | d8 | y8 | d9 | d14 | d21 | d25 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 0.0035 | 0.245 | -0.0035 | -10.941 | -2.459 | -3.94 | -2.583000E-04 | -1.348000E-04 | -7.347000E-06 | -4.714000E-06 | -2.388000E-06 | -1.119000E-06 | -6.459000E-07 | 2.8 |
| 2 | infinity | 0.0018 | 0.197 | -0.0018 | -6.539 | -7.894 | -2.91 | -1.716000E-04 | -8.671000E-05 | -2.751000E-06 | -1.823000E-06 | 2.118000E-06 | 2.638000E-06 | 3.842000E-07 | not given |
| 3 | infinity | 0.0011 | 0.223 | -0.0011 | -2 | -13.343 | -2 | -9.456000E-05 | -4.806000E-05 | -3.118000E-06 | -1.274000E-06 | 2.098000E-07 | 9.920000E-08 | 5.763000E-08 | 4.7 |
| 4 | 300 | 0.0065 | 0.298 | -0.0065 | -10.941 | -2.459 | -3.94 | -4.924000E-04 | -2.575000E-04 | -1.601000E-05 | -1.076000E-05 | -3.384000E-06 | -2.393000E-06 | -1.132000E-06 | 2.8 |
| 5 | 300 | 0.0048 | 0.334 | -0.0048 | -6.539 | -7.894 | -2.91 | -4.066000E-04 | -2.107000E-04 | -1.275000E-05 | -9.004000E-06 | 7.650000E-07 | 8.904000E-07 | -2.843000E-07 | not given |
| 6 | 300 | 0.0042 | 0.41 | -0.0042 | -2 | -13.343 | -2 | -3.336000E-04 | -1.756000E-04 | -1.574000E-05 | -9.750000E-06 | -7.970000E-07 | -1.501000E-06 | -6.338000E-07 | 4.7 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -81.296 | 2 | 1.8147 / 37 | surface 2 in the patent |
| 4 | even asphere | 5.563 | -2 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 9.2 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | coordinate break |  | d8 |  |  |
| 9 | XY polynomial | infinity | d9 | mirror | deformable mirror, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | coordinate break |  | -5.5 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -64.675 | -2.5 | 1.8467 / 23.8 | surface 9 in the patent |
| 14 | sphere | 59.724 | d14 | air | surface 10 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | -1 | air | stop, surface 11 in the patent |
| 17 | even asphere | -6.487 | -2 | 1.7433 / 49.3 | surface 12 in the patent |
| 18 | sphere | -23.653 | -2.67 | air | surface 13 in the patent |
| 19 | sphere | -13.149 | -2.5 | 1.497 / 81.6 | surface 14 in the patent |
| 20 | sphere | 4.824 | -1.8 | 1.8052 / 25.4 | surface 15 in the patent |
| 21 | even asphere | -12.386 | d21 | air | surface 16 in the patent |
| 22 | sphere | 8.26 | -1.38 | 1.7859 / 44.2 | surface 17 in the patent |
| 23 | sphere | 15.127 | -1 | air | surface 18 in the patent |
| 24 | sphere | -9.062 | -3.32 | 1.5831 / 59.4 | surface 19 in the patent |
| 25 | even asphere | 10.68 | d25 | air | surface 20 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | -1 | 1.5477 / 62.8 | surface 21 in the patent |
| 28 | sphere | infinity | -0.5 | air | surface 22 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 23 in the patent |
| 31 | sphere | infinity | -0.5 | air | surface 24 in the patent |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -8.888700E-04 | -6.574300E-06 | -5.350700E-07 | 3.551100E-10 |
| 17 | -1.1863 | -5.235800E-04 | -5.951000E-06 | -2.722200E-08 | -5.304300E-09 |
| 21 | 0 | -0.0012905 | -5.234300E-05 | 2.607600E-06 | -3.030500E-07 |
| 25 | 1.8193 | -8.257000E-04 | 3.786600E-06 | -2.760200E-07 | 4.127200E-09 |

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
| 2 | 0 | 0.341 | 0 | 0 | 0 | decenter first |
| 5 | 0 | -0.341 | 0 | 0 | 0 | tilts first |
| 7 | 0 | 0.362 | -45 | 0 | 0 | decenter first |
| 8 | 0 | y8 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -y8 | 0 | 0 | 0 | tilts first |
| 11 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 12 | 0 | -0.038 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 0.051 | 0 | 0 | 0 | decenter first |
| 26 | 0 | -0.013 | 0 | 0 | 0 | decenter first |
| 29 | 0 | 0.018 | 0.31 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.42 | mm | 0.06 | printed | embodiment 1 in text.md |
| f_3 | focal length (absolute value) | position 3 | 8.85 | mm | 0.05 | printed | embodiment 1 in text.md |
| f_G2 | focal length of the group from surface 17 to 21 (absolute value) | alone in air | 17.04 | mm | 0.07 | printed | table of the conditions in text.md |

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
- C6 of the mirror at position 6: the text prints +0.1756 x 10^-3, all others of the row are
  negative. With the minus sign the light is sharp (0.0005 instead of 0.04 mm). C8 at position 5:
  the text prints +0.1275 x 10^-4, read as negative for the same reason (0.0004 instead of 0.0015
  mm).
- C4 at position 5: the text prints "-4066 x 10^-3", read as -0.4066 x 10^-3.
- Check: rays were traced through this lens at every position with the full aperture. In the
  middle of the picture they meet within 0.0006, 0.0003, 0.0002, 0.0009, 0.0004, 0.0005 mm, root
  mean square, and at points about 1.4 mm to the side and 1 mm up and down within 0.0014, 0.0007,
  0.0006, 0.0024, 0.0018, 0.0018 mm. The middle position was taken with an F-number between the
  two ends.
