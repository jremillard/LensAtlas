# Zoom lens with a deformable mirror, 6 to 12 mm

- lens: US6961187B2/example-2
- source: US6961187B2
- example: Numerical data 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. A thin mirror in the front group folds the light by 90
degrees, and electrodes bend it. Its changing shape keeps the picture sharp while only one group
moves for the zoom.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K = 0 is a sphere.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j.
  In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²), C15
  (y⁴).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.
- The mirror is turned by the printed 45 degrees. A coordinate break of the same angle before and
  after it makes the axis follow the middle ray.
- The terms C4, C6, C8, C10, C11, C13, C15 of the deformable mirror change with the position. They
  are columns of the table in the System section.

## System

- Object at infinity.
- Stop: surface 10.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 25, plane.

| position | d9 | d10 | d13 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.61 | -13.97 | -0.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8 | 23.83 | 18.435 |
| 2 | -7.87 | -5.94 | -4.27 | -3.1575E-04 | 5.4047E-06 | -1.4554E-05 | -5.4077E-06 | -1.0082E-06 | -3.9100E-07 | -5.3885E-06 | not given | not given | not given |
| 3 | -0.69 | -0.5 | -16.89 | -1.5681E-04 | -1.3345E-04 | -9.7877E-06 | -3.0864E-06 | -6.5207E-05 | -7.6455E-05 | -9.9537E-06 | 4.3 | 12.455 | 9.46 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.98 | 4 | 1.7910 / 38.4 |  |
| 2 | sphere | 4.65 | 6.61 | air |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 5 | coordinate break |  | -4 |  |  |
| 6 | sphere | 15.85 | -1.54 | 1.7725 / 49.6 |  |
| 7 | even asphere | 8.13 | -0.5 | air |  |
| 8 | sphere | -18.66 | -1 | 1.8304 / 26.6 |  |
| 9 | sphere | -12.1 | d9 | air |  |
| 10 | sphere | infinity | d10 | air | stop |
| 11 | sphere | -14.1 | -6.16 | 1.7173 / 30.0 |  |
| 12 | sphere | 7.67 | -1 | 1.8467 / 23.8 |  |
| 13 | sphere | -84.69 | d13 | air |  |
| 14 | even asphere | -13.07 | -3.93 | 1.7754 / 47.4 |  |
| 15 | sphere | 39.06 | -3.25 | air |  |
| 16 | sphere | 11.87 | -1 | 1.7346 / 27.7 |  |
| 17 | sphere | 49.79 | -1 | 1.8467 / 23.8 |  |
| 18 | sphere | -7.44 | -0.54 | air |  |
| 19 | sphere | -8.64 | -3.97 | 1.6820 / 56.1 |  |
| 20 | even asphere | 6.01 | -0.57 | air |  |
| 21 | sphere | infinity | -1.44 | 1.5477 / 62.8 | filter |
| 22 | sphere | infinity | -0.8 | air |  |
| 23 | sphere | infinity | -0.6 | 1.5163 / 64.1 | cover glass |
| 24 | sphere | infinity | -1.38 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.4592E-05 | 7.1762E-06 | -3.8853E-07 | 7.7225E-09 |
| 14 | 0 | -6.6592E-05 | 2.1610E-06 | -7.2551E-08 | 5.5059E-10 |
| 20 | 0 | -2.6909E-03 | 7.0023E-05 | -1.7726E-06 | 1.3787E-10 |

| term | surface 4 |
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
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 24 to the paraxial image | position 1 | -1.38 | mm | 0.05 | printed | Numerical data 2 |

## Printed but not compared

- The values of the conditions (powers of the mirror, η, D).
- The curves of the aberrations in the drawings.

## Notes

- Surface 7: the patent prints A8 (c) = -3.8853E-05. With it no sharp picture forms: the light of a
  point spreads over 0.13 mm in the middle and 0.7 mm at the edge. With -3.8853E-07 it is 0.004 and
  0.006 mm, and the picture is sharp at all three positions.
- The text says 6.0 to 12.0 mm for the focal length. The tables give 6.3 to 10.1 mm. The
  magnifications of the moving group that the patent prints (η) fit the tables better, so the text
  is taken as a rounded aim.
- Position 2: the patent gives no F-number and no field.
- Aperture: the F-number belongs to the focal length in the text, so the entrance pupil diameter is
  2.14 mm at position 1 and 2.79 mm at position 3.
- Field: the patent prints the full angles. The table has half of them, in x and in y. The vertical
  angle at position 3 is printed as 28.07, which does not fit the picture of 5.3 x 4.0 mm; 18.92
  does (12 mm focal length).
- Check: a separate trace of this file with the full aperture. The light of a point meets within
  0.004, 0.018 and 0.023 mm in the middle of the picture at positions 1 to 3, and within 0.006 and
  0.023 mm or better at the edges at positions 1 and 3, root mean square.
