# Zoom lens with a deformable mirror, 6.2 to 8.7 mm, embodiment 2

- lens: US6927920B2/embodiment-2
- source: US6927920B2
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
| 1 | infinity | -4.88 | -3.4 | -2.855000E-04 | -1.484000E-04 | -4.089000E-06 | -2.060000E-06 | 3.563000E-06 | 4.478000E-06 | 8.594000E-07 | 2.8 | 23.311 | 18.015 |
| 2 | infinity | -2.81 | -5.46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not given | 19.766 | 15.174 |
| 3 | infinity | -1 | -7.28 | -1.077000E-04 | -5.770000E-05 | -1.369000E-06 | -8.674000E-07 | -1.528000E-06 | -1.256000E-06 | -3.041000E-07 | 3.4 | 16.959 | 12.961 |
| 4 | 300 | -4.88 | -3.4 | -6.917000E-04 | -3.592000E-04 | -8.687000E-06 | -5.115000E-06 | 4.427000E-06 | 5.425000E-06 | 1.000000E-06 | 2.8 | 23.311 | 18.015 |
| 5 | 300 | -2.81 | -5.46 | -3.795000E-04 | -1.942000E-04 | -4.097000E-06 | -2.677000E-06 | 9.609000E-07 | 1.665000E-06 | -1.291000E-07 | not given | 19.766 | 15.174 |
| 6 | 300 | -1 | -7.28 | -5.224000E-04 | -2.658000E-04 | -6.243000E-06 | -3.812000E-06 | -5.822000E-07 | 2.475000E-07 | 2.954000E-07 | 3.4 | 16.959 | 12.961 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | even asphere | -58.5 | 1.2 | 1.7433 / 49.3 |  |
| 3 | even asphere | 12.32 | 8.63 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 6 | coordinate break |  | -5 |  |  |
| 7 | sphere | -8.67 | -1.49 | 1.6584 / 50.9 |  |
| 8 | sphere | -6.29 | -0.61 | air |  |
| 9 | sphere | -6.92 | -2.61 | 1.801 / 35 |  |
| 10 | sphere | -8.21 | d10 | air |  |
| 11 | sphere | infinity | -1 | air | stop |
| 12 | even asphere | -12.82 | -1.5 | 1.5891 / 61.1 |  |
| 13 | sphere | 16.62 | -0.21 | air |  |
| 14 | sphere | -5.26 | -2.34 | 1.497 / 81.5 |  |
| 15 | sphere | 161.25 | -1.1 | air |  |
| 16 | sphere | 669.86 | -1.01 | 1.8052 / 25.4 |  |
| 17 | sphere | -3.94 | d17 | air |  |
| 18 | sphere | -17.47 | -2.94 | 1.5891 / 61.1 |  |
| 19 | even asphere | 8.27 | -1.34 | air |  |
| 20 | sphere | infinity | -1.44 | 1.5477 / 62.8 |  |
| 21 | sphere | infinity | -0.8 | air |  |
| 22 | sphere | infinity | -0.6 | 1.5163 / 64.1 |  |
| 23 | sphere | infinity | -0.5 | air |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.624700E-06 | 9.807100E-07 | 0 | 0 |
| 3 | 0 | -1.114600E-04 | 3.868000E-06 | -6.208800E-08 | 1.129700E-09 |
| 12 | 0 | 3.113600E-04 | -7.114300E-06 | 1.300200E-06 | -6.883600E-08 |
| 19 | 0 | -0.0012234 | 4.983000E-05 | -2.537400E-06 | 6.137300E-08 |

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
| f_1 | focal length (absolute value) | position 1 | 6.15 | mm | 0.092 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 8.69 | mm | 0.13 | printed | text |
| image_distance_2 | distance from surface 23 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 2 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 7.374 mm.
- Field: calculated from the printed size of the picture, 5.3 x 4 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.005, 0.004, 0.005, 0.006, 0.006, 0.007 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.005, 0.004, 0.006, 0.007, 0.008, 0.009 mm.
