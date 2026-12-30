# Zoom lens with two deformable mirrors, 7.1 to 11.9 mm, embodiment 7

- lens: US6927920B2/embodiment-7
- source: US6927920B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. Two thin mirrors fold the light by 90 degrees each, and
electrodes bend them. It focuses on near objects and corrects the focus while zooming, so fewer
lenses have to move.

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
- The terms of the deformable mirrors change with the position. They are columns of the table in
  the System section. The letter a is for the first, b for the second mirror.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 30, plane.

| position | object distance | d10 | d17 | C4a | C6a | C8a | C10a | C11a | C13a | C15a | C4b | C6b | C8b | C10b | C11b | C13b | C15b | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | -8.11 | -3.44 | -2.959000E-04 | -2.344000E-04 | -5.887000E-07 | 5.270000E-06 | 1.004000E-06 | 1.695000E-06 | 1.377000E-07 | 4.127000E-04 | 6.767000E-05 | 1.751000E-05 | -1.996000E-05 | -1.706000E-06 | -8.451000E-07 | -3.113000E-06 | 2.8 | 20.362 | 15.648 |
| 2 | infinity | -4.12 | -7.43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -3.113000E-04 | -2.188000E-04 | -6.127000E-06 | -8.252000E-06 | -5.449000E-06 | -3.821000E-06 | -9.084000E-07 | not given | 15.677 | 11.959 |
| 3 | infinity | -1 | -10.55 | -6.792000E-04 | -4.345000E-04 | -1.672000E-06 | -1.217000E-06 | -3.657000E-07 | -9.645000E-07 | 1.810000E-07 | 7.130000E-05 | -3.914000E-04 | 7.527000E-06 | -3.782000E-05 | 2.091000E-06 | -6.043000E-06 | -5.430000E-06 | 3.5 | 12.524 | 9.517 |
| 4 | 300 | -8.11 | -3.44 | -6.866000E-04 | -3.704000E-04 | -1.159000E-05 | -7.552000E-06 | 3.098000E-06 | 3.139000E-06 | 8.728000E-07 | 9.262000E-04 | 4.102000E-04 | 7.257000E-05 | 4.337000E-05 | -5.018000E-06 | -1.267000E-06 | 1.344000E-06 | 2.8 | 20.362 | 15.648 |
| 5 | 300 | -4.12 | -7.43 | -2.944000E-04 | -1.585000E-18 | -4.107000E-06 | -2.805000E-06 | 4.024000E-07 | -8.054000E-08 | -6.982000E-08 | 6.530000E-04 | 7.690000E-04 | 4.556000E-05 | 6.140000E-05 | -7.665000E-06 | -2.409000E-06 | 2.986000E-06 | not given | 15.677 | 11.959 |
| 6 | 300 | -1 | -10.55 | -9.251000E-04 | -6.659000E-04 | -1.242000E-05 | -9.175000E-06 | -4.411000E-07 | 1.925000E-07 | 4.317000E-07 | 0.002059 | 4.400000E-05 | 2.088000E-04 | 5.172000E-05 | 3.725000E-06 | 1.117000E-05 | 1.691000E-06 | 3.5 | 12.524 | 9.517 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | even asphere | -14.83 | 1.2 | 1.7433 / 49.3 |  |
| 3 | even asphere | -72.56 | 8 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 6 | coordinate break |  | -6 |  |  |
| 7 | sphere | 82.61 | -0.8 | 1.6622 / 49.9 |  |
| 8 | sphere | -10.47 | -0.61 | air |  |
| 9 | sphere | -11.89 | -3.86 | 1.8467 / 23.8 |  |
| 10 | sphere | -36.83 | d10 | air |  |
| 11 | sphere | infinity | -1 | air | stop |
| 12 | even asphere | -16.54 | -1.86 | 1.5891 / 61.1 |  |
| 13 | sphere | 39.4 | -0.15 | air |  |
| 14 | sphere | -10.81 | -2.88 | 1.497 / 81.5 |  |
| 15 | sphere | 20.54 | -0.33 | air |  |
| 16 | sphere | -21.28 | -1 | 1.8467 / 23.8 |  |
| 17 | sphere | -7.85 | d17 | air |  |
| 18 | sphere | 7.55 | -1.27 | 1.8467 / 23.8 |  |
| 19 | sphere | 10.92 | -2 | 1.4901 / 70 |  |
| 20 | sphere | 7.75 | -0.2 | air |  |
| 21 | even asphere | 15.04 | -2 | 1.5891 / 61.1 |  |
| 22 | sphere | 7.38 | -4.5 | air |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 25 | coordinate break |  | 4.5 |  |  |
| 26 | sphere | infinity | 1.44 | 1.5477 / 62.8 |  |
| 27 | sphere | infinity | 0.8 | air |  |
| 28 | sphere | infinity | 0.6 | 1.5163 / 64.1 |  |
| 29 | sphere | infinity | 0.5 | air |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -9.052500E-06 | 2.354000E-07 | 2.119700E-08 | -2.030900E-10 |
| 3 | 0 | -1.237600E-04 | 4.428800E-07 | 2.093800E-08 | -2.198700E-10 |
| 12 | 0 | 2.480200E-04 | 1.709300E-07 | 5.235000E-08 | -7.279400E-10 |
| 21 | 0 | 5.500300E-04 | 3.436900E-06 | -3.352000E-08 | 2.923700E-09 |

| term | surface 5 | surface 24 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | C4a | C4b |
| x^0 y^2 | C6a | C6b |
| x^2 y^1 | C8a | C8b |
| x^0 y^3 | C10a | C10b |
| x^4 y^0 | C11a | C11b |
| x^2 y^2 | C13a | C13b |
| x^0 y^4 | C15a | C15b |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 23 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 25 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 7.14 | mm | 0.107 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 11.93 | mm | 0.179 | printed | text |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 9.442 mm.
- Field: calculated from the printed size of the picture, 5.3 x 4 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.002, 0.004, 0.003, 0.002, 0.004, 0.002 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.004, 0.005, 0.006, 0.004, 0.004, 0.004 mm.
