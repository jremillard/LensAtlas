# Zoom lens with a deformable mirror, 4 to 10 mm, embodiment 1

- lens: US6906867B2/embodiment-1
- source: US6906867B2
- example: Embodiment 1, in text.md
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
- Image: surface 26, plane.

| position | object distance | d6 | d10 | d14 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 10.11 | 6.24 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8 | 26.565 | 20.556 |
| 2 | infinity | 3.53 | 5.43 | 8.38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not given | 15.945 | 12.095 |
| 3 | infinity | 2.08 | 1.23 | 14.03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.2 | 11.310 | 8.531 |
| 4 | 300 | 10.11 | 6.24 | 1 | -4.312000E-04 | -2.273000E-04 | 4.060000E-05 | 1.992000E-05 | -1.372000E-06 | -4.923000E-06 | -1.499000E-06 | 2.8 | 26.565 | 20.556 |
| 5 | 300 | 3.53 | 5.43 | 8.38 | -0.001108 | -5.955000E-04 | 1.304000E-04 | 6.697000E-05 | -2.383000E-05 | -2.967000E-05 | -9.592000E-06 | not given | 15.945 | 12.095 |
| 6 | 300 | 2.08 | 1.23 | 14.03 | -0.002613 | -0.001381 | 2.183000E-04 | 1.230000E-04 | -9.181000E-06 | -2.217000E-05 | -1.017000E-05 | 4.2 | 11.310 | 8.531 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 16.47 | 1.2 | 1.7725 / 49.6 |  |
| 2 | sphere | 4.81 | 2.06 | air |  |
| 3 | sphere | 162.21 | 0.8 | 1.618 / 63.3 |  |
| 4 | sphere | 8.65 | 0.24 | air |  |
| 5 | sphere | 6.72 | 1.75 | 1.8467 / 23.8 |  |
| 6 | even asphere | 10.91 | d6 | air |  |
| 7 | sphere | infinity | 1 | air | stop |
| 8 | sphere | 32.8 | 2.49 | 1.6869 / 41 |  |
| 9 | sphere | -4.1 | 1.37 | 1.801 / 35 |  |
| 10 | sphere | -16.86 | d10 | air |  |
| 11 | sphere | 16.08 | 2.22 | 1.497 / 81.5 |  |
| 12 | sphere | -8.88 | 1.07 | air |  |
| 13 | sphere | -7.49 | 1.14 | 1.8467 / 23.8 |  |
| 14 | even asphere | -10.45 | d14 | air |  |
| 15 | sphere | -10.82 | 1 | 1.8467 / 23.8 |  |
| 16 | sphere | -20.92 | 2 | 1.7292 / 54.7 |  |
| 17 | even asphere | -7.05 | 4 | air |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -4.43 | air |  |
| 22 | sphere | infinity | -1 | 1.5477 / 62.8 |  |
| 23 | sphere | infinity | -0.5 | air |  |
| 24 | sphere | infinity | -0.5 | 1.5163 / 64.1 |  |
| 25 | sphere | infinity | -0.5 | air |  |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.584200E-04 | -2.140300E-06 | 6.603600E-07 | -2.893100E-08 |
| 14 | 0 | 5.667400E-05 | -2.298100E-06 | 1.215400E-07 | -6.042100E-09 |
| 17 | -0.21588 | 4.117600E-04 | 1.262700E-06 | 9.155100E-09 | 1.321500E-09 |

| term | surface 19 |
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
| 18 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 20 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4 | mm | 0.06 | printed | text |
| f_2 | focal length (absolute value) | position 2 | 7 | mm | 0.105 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 10 | mm | 0.15 | printed | text |
| image_distance_1 | distance from surface 25 to the paraxial image | position 1 | -0.5 | mm | 0.1 | printed | embodiment 1 in text.md |
| image_distance_2 | distance from surface 25 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 1 in text.md |
| image_distance_3 | distance from surface 25 to the paraxial image | position 3 | -0.5 | mm | 0.1 | printed | embodiment 1 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number.
- Field: calculated from the printed size of the picture, 4 x 3 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.002, 0.002, 0.005, 0.002, 0.003, 0.004 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.004, 0.019, 0.005, 0.004, 0.023, 0.008 mm.
