# Zoom lens with a deformable mirror, 5.5 to 7.7 mm, embodiment 1

- lens: US6927920B2/embodiment-1
- source: US6927920B2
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

A zoom lens for small cameras by Olympus. A thin mirror folds the light by 90 degrees, and
electrodes bend it. It focuses on near objects and corrects the focus while zooming, so fewer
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
- The terms of the deformable mirror change with the position. They are columns of the table in
  the System section.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 24, plane.

| position | object distance | d10 | d17 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | -4.51 | -4.01 | -2.620000E-04 | -1.499000E-04 | 2.868000E-06 | -4.234000E-07 | 5.954000E-07 | 2.226000E-06 | 1.669000E-07 | 2.8 | 25.807 | 20.050 |
| 2 | infinity | -2.56 | -5.96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not given | 21.818 | 16.812 |
| 3 | infinity | -1 | -7.52 | -1.983000E-04 | -1.084000E-04 | 1.210000E-06 | -6.980000E-07 | -5.001000E-08 | 1.603000E-08 | 1.154000E-07 | 3.4 | 18.900 | 14.488 |
| 4 | 300 | -4.51 | -4.01 | -7.545000E-04 | -4.058000E-04 | -1.345000E-06 | -3.000000E-06 | -6.658000E-07 | 9.280000E-07 | -2.434000E-07 | 2.8 | 25.807 | 20.050 |
| 5 | 300 | -2.56 | -5.96 | -4.217000E-04 | -2.221000E-04 | 7.816000E-07 | -1.264000E-06 | -1.622000E-06 | -3.729000E-07 | -4.477000E-07 | not given | 21.818 | 16.812 |
| 6 | 300 | -1 | -7.52 | -6.827000E-04 | -3.547000E-04 | 2.216000E-07 | -2.467000E-06 | -2.540000E-06 | -7.070000E-07 | -6.478000E-07 | 3.4 | 18.900 | 14.488 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | 30.47 | 1.2 | 1.7433 / 49.3 |  |
| 3 | even asphere | 8.1 | 8 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 6 | coordinate break |  | -6 |  |  |
| 7 | sphere | -11.43 | -1.5 | 1.7433 / 49.3 |  |
| 8 | sphere | -7.24 | -0.45 | air |  |
| 9 | sphere | -6.66 | -1.41 | 1.8467 / 23.8 |  |
| 10 | sphere | -7.94 | d10 | air |  |
| 11 | sphere | infinity | -1 | air | stop |
| 12 | even asphere | -12.64 | -1.5 | 1.5891 / 61.1 |  |
| 13 | sphere | 14.44 | -0.15 | air |  |
| 14 | sphere | -5.11 | -1.81 | 1.497 / 81.5 |  |
| 15 | sphere | -100.34 | -1.05 | air |  |
| 16 | sphere | -21.76 | -1 | 1.8467 / 23.8 |  |
| 17 | sphere | -3.87 | d17 | air |  |
| 18 | sphere | -45 | -2.53 | 1.5891 / 61.1 |  |
| 19 | even asphere | 5.91 | -1.21 | air |  |
| 20 | sphere | infinity | -1.44 | 1.5477 / 62.8 |  |
| 21 | sphere | infinity | -0.8 | air |  |
| 22 | sphere | infinity | -0.6 | 1.5163 / 64.1 |  |
| 23 | sphere | infinity | -0.5 | air |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.127300E-04 | 1.995700E-06 | -4.645000E-08 | -2.111800E-10 |
| 12 | 0 | 4.145500E-04 | -4.339500E-06 | 1.442600E-06 | -9.266900E-08 |
| 19 | 0 | -0.0025869 | 5.156700E-05 | -1.696300E-06 | 1.732000E-08 |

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
| f_1 | focal length (absolute value) | position 1 | 5.48 | mm | 0.082 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 7.74 | mm | 0.116 | printed | text |
| image_distance_2 | distance from surface 23 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 1 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- C4 at position 6: the text prints +0.6827 x 10^-3. All other values of the row are negative;
  with -0.6827 x 10^-3 the light of a near object is sharp (0.003 instead of 0.042 mm). A lost
  minus sign.
- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 6.619 mm.
- Field: calculated from the printed size of the picture, 5.3 x 4 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.004, 0.001, 0.002, 0.004, 0.003, 0.003 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within nan, 0.001, 0.003, nan, 0.004, 0.005 mm.
