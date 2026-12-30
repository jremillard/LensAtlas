# Zoom lens with a deformable mirror, 4.7 to 6.7 mm, embodiment 5

- lens: US6927920B2/embodiment-5
- source: US6927920B2
- example: Embodiment 5, in text.md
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
| 1 | infinity | -4.09 | -2.5 | 2.333000E-05 | 1.189000E-05 | -3.877000E-06 | -1.190000E-06 | 5.844000E-06 | 5.814000E-06 | 1.397000E-06 | 2.8 | 23.139 | 17.771 |
| 2 | infinity | -2.46 | -4.14 | 4.534000E-04 | 2.352000E-04 | -1.534000E-06 | 1.910000E-06 | -1.311000E-06 | -2.703000E-06 | -4.743000E-07 | not given | 19.353 | 14.758 |
| 3 | infinity | -1 | -5.59 | 8.940000E-05 | 4.308000E-05 | 1.511000E-06 | 5.476000E-07 | -5.379000E-06 | -5.762000E-06 | -1.374000E-06 | 3.5 | 16.621 | 12.619 |
| 4 | 300 | -4.09 | -2.5 | -3.912000E-04 | -2.068000E-04 | -4.828000E-06 | -3.362000E-06 | 3.679000E-06 | 3.846000E-06 | 9.066000E-07 | 2.8 | 23.139 | 17.771 |
| 5 | 300 | -2.46 | -4.14 | 3.594000E-05 | 1.760000E-05 | 1.810000E-06 | 6.621000E-07 | -3.500000E-06 | -3.642000E-06 | -9.087000E-07 | not given | 19.353 | 14.758 |
| 6 | 300 | -1 | -5.59 | -3.351000E-04 | -1.717000E-04 | -1.177000E-06 | -2.459000E-06 | -7.348000E-06 | -6.718000E-06 | -1.891000E-06 | 3.5 | 16.621 | 12.619 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | 22.53 | 1.2 | 1.686 / 51.4 |  |
| 3 | even asphere | 6.12 | 8 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 6 | coordinate break |  | -5 |  |  |
| 7 | sphere | -13.17 | -0.8 | 1.7433 / 49.3 |  |
| 8 | sphere | -8.43 | -0.37 | air |  |
| 9 | sphere | -6.61 | -2 | 1.8467 / 23.8 |  |
| 10 | sphere | -7.19 | d10 | air |  |
| 11 | sphere | infinity | -1 | air | stop |
| 12 | even asphere | -12.14 | -1.5 | 1.5891 / 61.1 |  |
| 13 | sphere | 13.83 | -0.15 | air |  |
| 14 | sphere | -4.99 | -1.74 | 1.497 / 81.5 |  |
| 15 | sphere | 53.88 | -0.9 | air |  |
| 16 | sphere | -14.76 | -1.2 | 1.8467 / 23.8 |  |
| 17 | sphere | -3.35 | d17 | air |  |
| 18 | sphere | -42.69 | -2 | 1.5891 / 61.1 |  |
| 19 | even asphere | 7.33 | -1.4 | air |  |
| 20 | sphere | infinity | -1.44 | 1.5477 / 62.8 |  |
| 21 | sphere | infinity | -0.8 | air |  |
| 22 | sphere | infinity | -0.6 | 1.5163 / 64.1 |  |
| 23 | sphere | infinity | -0.5 | air |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.490000E-04 | -3.320400E-06 | 2.540400E-08 | -8.652300E-09 |
| 12 | 0 | 7.155600E-04 | -1.433600E-05 | 4.369200E-06 | -3.031800E-07 |
| 19 | 0 | -0.0010166 | 3.430800E-05 | -6.457100E-07 | 1.461400E-08 |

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
| f_1 | focal length (absolute value) | position 1 | 4.68 | mm | 0.07 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 6.7 | mm | 0.1 | printed | text |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 5.694 mm.
- Field: calculated from the printed size of the picture, 4 x 3 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.002, 0.004, 0.006, 0.001, 0.004, 0.006 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.003, 0.006, 0.006, 0.003, 0.006, 0.006 mm.
