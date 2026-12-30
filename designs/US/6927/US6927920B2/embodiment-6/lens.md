# Zoom lens with a deformable mirror, 4.8 to 8.9 mm, embodiment 6

- lens: US6927920B2/embodiment-6
- source: US6927920B2
- example: Embodiment 6, in text.md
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
| 1 | infinity | -8.25 | -1.32 | -1.050000E-04 | -5.252000E-05 | -5.658000E-06 | -1.924000E-06 | 5.585000E-06 | 6.128000E-06 | 1.364000E-06 | 2.8 | 22.620 | 17.354 |
| 2 | infinity | -3.99 | -5.58 | 5.382000E-04 | 2.787000E-04 | -5.258000E-06 | 6.389000E-07 | -6.362000E-06 | -7.801000E-06 | -1.718000E-06 | not given | 15.989 | 12.129 |
| 3 | infinity | -1 | -8.57 | -1.525000E-05 | -8.943000E-06 | 4.209000E-07 | -1.642000E-07 | -7.457000E-06 | -7.828000E-06 | -1.832000E-06 | 4.2 | 12.679 | 9.577 |
| 4 | 300 | -8.25 | -1.32 | -5.104000E-04 | -2.672000E-04 | -7.952000E-06 | -4.258000E-06 | 5.948000E-06 | 6.799000E-06 | 1.400000E-06 | 2.8 | 22.620 | 17.354 |
| 5 | 300 | -3.99 | -5.58 | 1.341000E-04 | 6.889000E-05 | 3.004000E-06 | 1.262000E-06 | -6.452000E-06 | -6.266000E-06 | -1.735000E-06 | not given | 15.989 | 12.129 |
| 6 | 300 | -1 | -8.57 | -4.302000E-04 | -2.167000E-04 | -2.887000E-06 | -2.989000E-06 | -7.643000E-06 | -7.248000E-06 | -2.027000E-06 | 4.2 | 12.679 | 9.577 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | -41.63 | 1.7 | 1.49 / 70 |  |
| 3 | even asphere | 9.69 | 10 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 6 | coordinate break |  | -5 |  |  |
| 7 | sphere | -9.66 | -1.5 | 1.5483 / 43.7 |  |
| 8 | sphere | -5.92 | -0.61 | air |  |
| 9 | sphere | -6.4 | -3 | 1.7875 / 44.4 |  |
| 10 | sphere | -7.74 | d10 | air |  |
| 11 | sphere | infinity | -1 | air | stop |
| 12 | even asphere | -13.85 | -1.5 | 1.5891 / 61.1 |  |
| 13 | sphere | 13.89 | -0.63 | air |  |
| 14 | sphere | -4.94 | -2.01 | 1.497 / 81.5 |  |
| 15 | sphere | -12.09 | -1.25 | air |  |
| 16 | sphere | -22.64 | -1.47 | 1.8467 / 23.8 |  |
| 17 | sphere | -3.82 | d17 | air |  |
| 18 | sphere | -10.15 | -2.78 | 1.5891 / 61.1 |  |
| 19 | even asphere | 7.9 | -1 | air |  |
| 20 | sphere | infinity | -1.44 | 1.5477 / 62.8 |  |
| 21 | sphere | infinity | -0.8 | air |  |
| 22 | sphere | infinity | -0.6 | 1.5163 / 64.1 |  |
| 23 | sphere | infinity | -0.5 | air |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.824700E-04 | 1.461400E-06 | -5.582800E-08 | 2.908800E-10 |
| 12 | 0 | 2.879900E-04 | -2.455700E-05 | 6.081700E-06 | -5.123100E-07 |
| 19 | 0 | -0.0014751 | 4.153900E-05 | -1.288100E-06 | 1.927700E-08 |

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
| f_1 | focal length (absolute value) | position 1 | 4.8 | mm | 0.072 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 8.89 | mm | 0.133 | printed | text |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- A4 of surface 18 in the patent (ASP[3]): the text prints -0.14751 x 10^-2. With the plus sign
  the picture is much sharper away from the middle at all six positions (0.006 instead of 0.03 to
  0.07 mm at position 3).
- The light at positions 2 and 5 is less sharp than at the others (0.02 to 0.03 mm). The two
  moving distances of the middle position add up to the right sum, and the mirror power agrees
  with the printed one, so the cause is not known.
- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 6.98 mm.
- Field: calculated from the printed size of the picture, 4 x 3 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.006, 0.021, 0.006, 0.007, 0.030, 0.006 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within nan, 0.024, 0.006, nan, 0.034, 0.007 mm.
