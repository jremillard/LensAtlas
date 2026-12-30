# Zoom lens with a deformable mirror, 4.8 to 6.7 mm, embodiment 4

- lens: US6927920B2/embodiment-4
- source: US6927920B2
- example: Embodiment 4, in text.md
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
| 1 | infinity | -4.04 | -1.83 | -2.092000E-04 | -1.097000E-04 | -4.827000E-06 | -1.774000E-06 | 7.025000E-06 | 7.642000E-06 | 1.833000E-06 | 2.8 | 22.705 | 17.422 |
| 2 | infinity | -2.46 | -3.42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | not given | 19.424 | 14.813 |
| 3 | infinity | -1 | -4.87 | -1.768000E-04 | -9.391000E-05 | -8.284000E-07 | -1.194000E-06 | -2.567000E-06 | -1.743000E-06 | -5.602000E-07 | 3.5 | 16.739 | 12.711 |
| 4 | 300 | -4.04 | -1.83 | -5.943000E-04 | -3.104000E-04 | -8.890000E-06 | -4.818000E-06 | 9.087000E-06 | 1.067000E-05 | 2.189000E-06 | 2.8 | 22.705 | 17.422 |
| 5 | 300 | -2.46 | -3.42 | -3.505000E-04 | -1.794000E-04 | -2.404000E-06 | -2.137000E-06 | 1.360000E-06 | 3.101000E-06 | 7.518000E-08 | not given | 19.424 | 14.813 |
| 6 | 300 | -1 | -4.87 | -5.650000E-04 | -2.866000E-04 | -4.196000E-06 | -4.316000E-06 | -1.341000E-06 | 1.004000E-06 | -6.562000E-07 | 3.5 | 16.739 | 12.711 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | -28.79 | 1.2 | 1.6864 / 31.4 |  |
| 3 | even asphere | 11.58 | 8 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 6 | coordinate break |  | -5 |  |  |
| 7 | sphere | -6.59 | -0.8 | 1.726 / 51.8 |  |
| 8 | sphere | -5.06 | -0.58 | air |  |
| 9 | sphere | -5.5 | -2 | 1.85 / 24 |  |
| 10 | sphere | -5.99 | d10 | air |  |
| 11 | sphere | infinity | -1 | air | stop |
| 12 | even asphere | -8.86 | -1.5 | 1.5891 / 61.1 |  |
| 13 | sphere | 16.32 | -0.96 | air |  |
| 14 | sphere | -5.93 | -2.11 | 1.497 / 81.5 |  |
| 15 | sphere | 8.29 | -0.83 | air |  |
| 16 | sphere | 16.16 | -1 | 1.8467 / 23.8 |  |
| 17 | sphere | -3.69 | d17 | air |  |
| 18 | sphere | -20.45 | -2 | 1.5891 / 61.1 |  |
| 19 | even asphere | 5.89 | -1 | air |  |
| 20 | sphere | infinity | -1.44 | 1.5477 / 62.8 |  |
| 21 | sphere | infinity | -0.8 | air |  |
| 22 | sphere | infinity | -0.6 | 1.5163 / 64.1 |  |
| 23 | sphere | infinity | -0.5 | air |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.308400E-04 | 4.764100E-06 | -1.602800E-07 | 1.794400E-09 |
| 12 | 0 | 0.0010073 | 2.748900E-06 | 4.512900E-06 | -1.857500E-07 |
| 19 | 0 | -0.0022698 | 6.301700E-05 | -2.464000E-06 | 6.241900E-08 |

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
| f_1 | focal length (absolute value) | position 1 | 4.78 | mm | 0.072 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 6.65 | mm | 0.1 | printed | text |
| image_distance_2 | distance from surface 23 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 4 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- A4 of surface 3: the sign printed in the text is turned. With the printed sign the picture is
  blurred away from the middle at all six positions (0.03 mm), with the other one it is sharp
  (0.006 mm).
- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 5.672 mm.
- Field: calculated from the printed size of the picture, 4 x 3 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.006, 0.006, 0.006, 0.007, 0.008, 0.008 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.005, 0.006, 0.007, 0.007, 0.009, 0.009 mm.
