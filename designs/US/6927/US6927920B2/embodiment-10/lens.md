# Zoom lens with a deformable mirror, 4 to 10 mm, embodiment 10

- lens: US6927920B2/embodiment-10
- source: US6927920B2
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. A thin mirror folds the light by 90 degrees, and
electrodes bend it. It focuses on near objects, so fewer lenses have to move.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so distances and radii change their sign. The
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
- The mirror is turned by the printed 45 degrees. A coordinate break of the same angle before and
  after it makes the axis follow the middle ray.
- The terms of the deformable mirror change with the position. They are columns of the table in
  the System section.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 26, plane.

| position | object distance | d10 | d14 | d19 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | -9.79 | -1 | -1.71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8 | 26.565 | 20.556 |
| 2 | infinity | -3.62 | -3.09 | -5.79 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not given | 15.933 | 12.085 |
| 3 | infinity | -1 | -1 | -10.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.9 | 11.310 | 8.531 |
| 4 | 300 | -9.79 | -1 | -1.71 | -5.787000E-04 | -3.101000E-04 | -1.000000E-05 | -5.066000E-06 | 2.234000E-06 | 3.180000E-06 | 6.290000E-07 | 2.8 | 26.565 | 20.556 |
| 5 | 300 | -3.62 | -3.09 | -5.79 | -5.394000E-04 | -2.755000E-04 | -3.985000E-06 | -1.636000E-06 | -3.496000E-06 | 7.594000E-07 | -7.623000E-07 | not given | 15.933 | 12.085 |
| 6 | 300 | -1 | -1 | -10.5 | -5.774000E-04 | -2.875000E-04 | -4.936000E-06 | -2.879000E-06 | -2.316000E-07 | 5.011000E-06 | -4.072000E-07 | 4.9 | 11.310 | 8.531 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 31.03 | 1.2 | 1.7725 / 49.6 |  |
| 2 | sphere | 9.43 | 7.5 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 6 | coordinate break |  | -6 |  |  |
| 7 | sphere | -18.86 | -0.8 | 1.7433 / 49.3 |  |
| 8 | even asphere | -7.44 | -0.51 | air |  |
| 9 | sphere | -7.54 | -1.5 | 1.8467 / 23.8 |  |
| 10 | sphere | -11.2 | d10 | air |  |
| 11 | sphere | infinity | -1 | air | stop |
| 12 | sphere | -67.49 | -1.5 | 1.7292 / 54.7 |  |
| 13 | sphere | 5.08 | -0.8 | 1.7627 / 37.4 |  |
| 14 | sphere | 15.76 | d14 | air |  |
| 15 | even asphere | -6.41 | -1.87 | 1.7433 / 49.3 |  |
| 16 | sphere | -63.7 | -0.99 | air |  |
| 17 | sphere | -16.87 | -2.09 | 1.6667 / 54.4 |  |
| 18 | sphere | 14.77 | -1.01 | 1.7666 / 27.2 |  |
| 19 | sphere | -3.41 | d19 | air |  |
| 20 | sphere | -16.41 | -2.23 | 1.6935 / 53.2 |  |
| 21 | even asphere | 8.22 | -1 | air |  |
| 22 | sphere | infinity | -1 | 1.5477 / 62.8 |  |
| 23 | sphere | infinity | -0.5 | air |  |
| 24 | sphere | infinity | -0.5 | 1.5163 / 64.1 |  |
| 25 | sphere | infinity | -0.5 | air |  |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.74873 | -1.187200E-04 | -9.902200E-06 | 5.549300E-07 | -1.739900E-08 |
| 15 | 0.33506 | 3.571300E-04 | -5.743900E-06 | 2.470400E-06 | -1.401700E-07 |
| 21 | -0.42108 | -0.0014533 | 1.032600E-04 | -4.485300E-06 | 7.304300E-08 |

| term | surface 5 |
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
| 4 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4 | mm | 0.06 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 10 | mm | 0.15 | printed | text |
| image_distance_1 | distance from surface 25 to the paraxial image | position 1 | -0.5 | mm | 0.1 | printed | embodiment 10 in text.md |
| image_distance_2 | distance from surface 25 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 10 in text.md |
| image_distance_3 | distance from surface 25 to the paraxial image | position 3 | -0.5 | mm | 0.1 | printed | embodiment 10 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- The text prints one term of ASP[3] with 10^3 instead of 10^-3, and another as "-7 -3043" instead
  of -7.3043. Both are corrected.
- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 7.006 mm.
- Field: calculated from the printed size of the picture, 4 x 3 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.002, 0.007, 0.002, 0.002, 0.009, 0.002 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within nan, 0.031, 0.002, nan, 0.037, 0.003 mm.
