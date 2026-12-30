# Zoom lens with a deformable mirror, 4.5 to 13.5 mm, embodiment 4

- lens: US6906867B2/embodiment-4
- source: US6906867B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 15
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
- Stop: surface 10.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 31, plane.

| position | object distance | d2 | d9 | d10 | d15 | d22 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 1 | 8.93 | 10.98 | 2.15 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8 | 26.463 | 20.472 |
| 2 | infinity | 8.25 | 1.68 | 5.98 | 2.45 | 9.71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not given | 13.976 | 10.574 |
| 3 | infinity | 8.93 | 1 | 0.8 | 2 | 15.33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.8 | 9.421 | 7.094 |
| 4 | 300 | 1 | 8.93 | 10.98 | 2.15 | 5 | -4.174000E-04 | -2.283000E-04 | 3.750000E-05 | 2.178000E-05 | -1.816000E-06 | -3.857000E-06 | -1.527000E-06 | 2.8 | 26.463 | 20.472 |
| 5 | 300 | 8.25 | 1.68 | 5.98 | 2.45 | 9.71 | -0.001591 | -8.523000E-04 | 1.378000E-04 | 7.433000E-05 | -9.126000E-06 | -1.775000E-05 | -5.854000E-06 | not given | 13.976 | 10.574 |
| 6 | 300 | 8.93 | 1 | 0.8 | 2 | 15.33 | -0.00353 | -0.001858 | 2.460000E-04 | 1.351000E-04 | -1.579000E-05 | -2.547000E-05 | -1.071000E-05 | 4.8 | 9.421 | 7.094 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 43.06 | 4 | 1.7725 / 49.6 |  |
| 2 | sphere | infinity | d2 | air |  |
| 3 | sphere | 19.74 | 1 | 1.7725 / 49.6 |  |
| 4 | sphere | 7.15 | 2.96 | air |  |
| 5 | sphere | 432.39 | 1 | 1.4875 / 70.2 |  |
| 6 | sphere | 19.19 | 4.5 | air |  |
| 7 | sphere | -9.25 | 1 | 1.4875 / 70.2 |  |
| 8 | sphere | 21.83 | 3.5 | 1.8052 / 25.4 |  |
| 9 | sphere | -103.66 | d9 | air |  |
| 10 | sphere | infinity | d10 | air | stop |
| 11 | even asphere | 12.23 | 3 | 1.5891 / 61.3 |  |
| 12 | sphere | -13.72 | 0.2 | air |  |
| 13 | sphere | -26.29 | 3 | 1.7725 / 49.6 |  |
| 14 | sphere | -163.98 | 1 | 1.801 / 35 |  |
| 15 | sphere | 61.02 | d15 | air |  |
| 16 | sphere | -39.1 | 1.2 | 1.8075 / 26.4 |  |
| 17 | sphere | 16.03 | 0.2 | air |  |
| 18 | even asphere | 9.59 | 4.63 | 1.5891 / 61.1 |  |
| 19 | sphere | -10.62 | 0.15 | air |  |
| 20 | sphere | -28.14 | 3.5 | 1.7322 / 27.6 |  |
| 21 | sphere | -6.28 | 1 | 1.8173 / 29.2 |  |
| 22 | sphere | -19.35 | d22 | air |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 25 | coordinate break |  | -5 |  |  |
| 26 | sphere | infinity | -0.4 | 1.5163 / 64.1 |  |
| 27 | sphere | infinity | -0.9 | 1.5477 / 62.8 |  |
| 28 | sphere | infinity | -0.4 | air |  |
| 29 | sphere | infinity | -0.38 | 1.5163 / 64.1 |  |
| 30 | sphere | infinity | -0.5 | air |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.26846 | -1.435500E-04 | -3.695000E-06 | 6.430200E-08 | -1.056100E-09 |
| 18 | -4.9694 | 1.968500E-04 | -5.957700E-06 | 1.386400E-07 | -1.004500E-09 |

| term | surface 24 |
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
| 23 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 25 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.5 | mm | 0.068 | printed | text |
| f_2 | focal length (absolute value) | position 2 | 9 | mm | 0.135 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 13.5 | mm | 0.202 | printed | text |
| image_distance_1 | distance from surface 30 to the paraxial image | position 1 | -0.5 | mm | 0.1 | printed | embodiment 4 in text.md |
| image_distance_2 | distance from surface 30 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 4 in text.md |
| image_distance_3 | distance from surface 30 to the paraxial image | position 3 | -0.5 | mm | 0.1 | printed | embodiment 4 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- The text prints the name of the mirror surface as "FF5[1]"; read as FFS[1].
- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number.
- Field: calculated from the printed size of the picture, 4.48 x 3.36 mm, and the focal length.
  The table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.002, 0.005, 0.002, 0.002, 0.005, 0.002 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.002, 0.004, 0.003, 0.003, 0.007, 0.007 mm.
