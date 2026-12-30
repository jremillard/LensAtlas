# Zoom lens with a deformable mirror, 4 to 10 mm, embodiment 2

- lens: US6906867B2/embodiment-2
- source: US6906867B2
- example: Embodiment 2, in text.md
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
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 25, plane.

| position | object distance | d6 | d10 | d15 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 11.1 | 6.39 | 4.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8 | 26.565 | 20.556 |
| 2 | infinity | 3.25 | 5.77 | 12.96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not given | 15.945 | 12.095 |
| 3 | infinity | 1.04 | 1 | 19.95 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.2 | 11.310 | 8.531 |
| 4 | 300 | 11.1 | 6.39 | 4.5 | -2.717000E-04 | -1.354000E-04 | 1.001000E-05 | 4.227000E-06 | -8.646000E-07 | -1.088000E-06 | -3.590000E-07 | 2.8 | 26.565 | 20.556 |
| 5 | 300 | 3.25 | 5.77 | 12.96 | -7.620000E-04 | -3.933000E-04 | 2.991000E-05 | 1.350000E-05 | -7.241000E-06 | -5.882000E-06 | -1.756000E-06 | not given | 15.945 | 12.095 |
| 6 | 300 | 1.04 | 1 | 19.95 | -0.001704 | -8.725000E-04 | 5.158000E-05 | 2.646000E-05 | 2.807000E-06 | 5.567000E-06 | 2.367000E-07 | 4.2 | 11.310 | 8.531 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 23.31 | 1.2 | 1.7725 / 49.6 |  |
| 2 | sphere | 4.74 | 1.97 | air |  |
| 3 | sphere | -52.35 | 1.29 | 1.7433 / 49.3 |  |
| 4 | even asphere | 9.11 | 0.52 | air |  |
| 5 | sphere | 11.52 | 5.16 | 1.8467 / 23.8 |  |
| 6 | sphere | -66.74 | d6 | air |  |
| 7 | sphere | infinity | 1 | air | stop |
| 8 | sphere | 56.17 | 5.4 | 1.7034 / 52.8 |  |
| 9 | sphere | -5.63 | 1.5 | 1.7644 / 38.2 |  |
| 10 | sphere | -23.83 | d10 | air |  |
| 11 | even asphere | 18.26 | 4 | 1.6883 / 53.4 |  |
| 12 | sphere | -22.28 | 0.15 | air |  |
| 13 | sphere | 23.11 | 2 | 1.7615 / 50.6 |  |
| 14 | sphere | -19.32 | 1 | 1.7269 / 32.5 |  |
| 15 | sphere | 9.72 | d15 | air |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 18 | coordinate break |  | -4.5 |  |  |
| 19 | even asphere | -10.67 | -3.2 | 1.6935 / 53.2 |  |
| 20 | sphere | 61.27 | -1.48 | air |  |
| 21 | sphere | infinity | -1 | 1.5477 / 62.8 |  |
| 22 | sphere | infinity | -0.5 | air |  |
| 23 | sphere | infinity | -0.5 | 1.5163 / 64.1 |  |
| 24 | sphere | infinity | -0.5 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.86365 | -8.826600E-04 | -1.995300E-06 | -3.615900E-07 | -1.207500E-08 |
| 11 | 2.678 | -1.497700E-04 | 1.424100E-06 | -1.775800E-07 | 5.831600E-09 |
| 19 | 0 | 1.851400E-04 | 3.706500E-06 | -1.323100E-07 | 5.163900E-09 |

| term | surface 17 |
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
| 16 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 18 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4 | mm | 0.06 | printed | text |
| f_2 | focal length (absolute value) | position 2 | 7 | mm | 0.105 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 10 | mm | 0.15 | printed | text |
| image_distance_1 | distance from surface 24 to the paraxial image | position 1 | -0.5 | mm | 0.1 | printed | embodiment 2 in text.md |
| image_distance_2 | distance from surface 24 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 2 in text.md |
| image_distance_3 | distance from surface 24 to the paraxial image | position 3 | -0.5 | mm | 0.1 | printed | embodiment 2 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- The text prints C6 at position 4 as "-0.1704 - 10^-2"; read as -0.1704 x 10^-2.
- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number.
- Field: calculated from the printed size of the picture, 4 x 3 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.002, 0.005, 0.003, 0.002, 0.007, 0.003 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.002, 0.051, 0.003, 0.003, 0.062, 0.005 mm.
