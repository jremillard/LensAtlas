# Zoom lens with a deformable mirror, 6.3 to 14.3 mm, embodiment 3

- lens: US6927920B2/embodiment-3
- source: US6927920B2
- example: Embodiment 3, in text.md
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
  C15 (y⁴), C17 (x⁴y), C19 (x²y³), C21 (y⁵).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y.
  Its thickness follows the new z axis.
- The mirror is turned by the printed 45 degrees. A coordinate break of the same angle before and
  after it makes the axis follow the middle ray.
- The terms of the deformable mirror change with the position. They are columns of the table in
  the System section.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

| position | object distance | d13 | d22 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | C17 | C19 | C21 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | -12.56 | -2.03 | -7.887000E-04 | -4.141000E-04 | -1.014000E-05 | 4.536000E-06 | 8.289000E-06 | 7.933000E-06 | 2.279000E-06 | -2.938000E-07 | 7.544000E-08 | -7.082000E-08 | 2.8 | 22.879 | 17.665 |
| 2 | infinity | -7.28 | -7.31 | -8.674000E-19 | -5.421000E-19 | 1.814000E-06 | 1.772000E-06 | 9.446000E-06 | 7.783000E-06 | 2.452000E-06 | 1.623000E-07 | -2.348000E-07 | 4.064000E-08 | not given | 16.423 | 12.541 |
| 3 | infinity | -1 | -13.59 | -9.872000E-04 | -5.039000E-04 | 6.911000E-06 | 2.476000E-07 | 9.715000E-06 | 9.975000E-06 | 2.712000E-06 | -5.628000E-07 | 4.162000E-07 | 4.552000E-08 | 4.9 | 10.542 | 7.995 |
| 4 | 300 | -12.56 | -2.03 | -0.001077 | -5.685000E-04 | 1.518000E-06 | 1.183000E-06 | 8.847000E-06 | 8.228000E-06 | 2.289000E-06 | -4.227000E-07 | 2.028000E-08 | -2.609000E-08 | 2.8 | 22.879 | 17.665 |
| 5 | 300 | -7.28 | -7.31 | -2.094000E-04 | -1.046000E-04 | 6.295000E-06 | 1.966000E-06 | 8.051000E-06 | 7.237000E-06 | 1.930000E-06 | -2.783000E-07 | 2.833000E-08 | -1.019000E-08 | not given | 16.423 | 12.541 |
| 6 | 300 | -1 | -13.59 | -0.001278 | -6.487000E-04 | 3.752000E-06 | -7.993000E-07 | 9.628000E-06 | 1.024000E-05 | 2.641000E-06 | -4.702000E-07 | 3.645000E-07 | -5.763000E-09 | 4.9 | 10.542 | 7.995 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -61.1 | 1.2 | 1.7017 / 43.4 |  |
| 4 | even asphere | 30.19 | 10.99 | air |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 8 | coordinate break |  | -6 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | -35.09 | -1.5 | 1.7775 / 50.1 |  |
| 11 | sphere | -17.63 | -0.48 | air |  |
| 12 | sphere | -11.06 | -4.4 | 1.8467 / 23.8 |  |
| 13 | sphere | -11.62 | d13 | air |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | -1 | air | stop |
| 16 | coordinate break |  | 0 |  |  |
| 17 | even asphere | -17.23 | -1.5 | 1.7433 / 49.3 |  |
| 18 | sphere | 32.15 | -1.63 | air |  |
| 19 | sphere | -6.17 | -3.19 | 1.497 / 81.5 |  |
| 20 | sphere | -43.62 | -0.45 | air |  |
| 21 | sphere | -23.97 | -1.43 | 1.8467 / 23.8 |  |
| 22 | sphere | -4.56 | d22 | air |  |
| 23 | even asphere | -27.79 | -3.38 | 1.5891 / 61.1 |  |
| 24 | even asphere | 6.99 | -2.09 | air |  |
| 25 | sphere | infinity | -1.44 | 1.5477 / 62.8 |  |
| 26 | sphere | infinity | -0.8 | air |  |
| 27 | sphere | infinity | -0.6 | 1.5163 / 64.1 |  |
| 28 | sphere | infinity | -0.5 | air |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.329100E-08 | 3.133600E-09 | 8.221200E-11 | 7.382400E-13 |
| 4 | 0 | -3.688200E-05 | 4.918000E-07 | -4.887300E-09 | 2.528700E-11 |
| 17 | 0 | 1.135500E-04 | -2.890400E-06 | 4.258100E-07 | -1.835300E-08 |
| 23 | 0 | -4.405500E-06 | 2.569000E-05 | -9.241400E-07 | 3.715600E-08 |
| 24 | 0 | -0.001282 | 4.131700E-05 | -8.785700E-07 | 1.739500E-08 |

| term | surface 7 |
|---|---|
| K | 0 |
| x^2 y^0 | C4 |
| x^0 y^2 | C6 |
| x^2 y^1 | C8 |
| x^0 y^3 | C10 |
| x^4 y^0 | C11 |
| x^2 y^2 | C13 |
| x^0 y^4 | C15 |
| x^4 y^1 | C17 |
| x^2 y^3 | C19 |
| x^0 y^5 | C21 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.14 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0.14 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 8 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 9 | 0 | -0.29 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.09 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.2 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 6.28 | mm | 0.094 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 14.24 | mm | 0.214 | printed | text |
| image_distance_2 | distance from surface 28 to the paraxial image | position 2 | -0.5 | mm | 0.1 | printed | embodiment 3 in text.md |

## Printed but not compared

- The values of the conditions (powers and focal lengths of the mirror, η).
- The curves of the aberrations in the drawings.

## Notes

- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does
  not say from where the 300 mm count; surface 1 is taken.
- Position 2: the patent gives no F-number. Its focal length is not printed either, the half field
  comes from the calculated one, 8.991 mm.
- Field: calculated from the printed size of the picture, 5.3 x 4 mm, and the focal length. The
  table has half angles, in x and in y.
- Check: a separate trace of this file with the full aperture. The light of a point in the middle
  of the picture meets within 0.007, 0.003, 0.002, 0.016, 0.020, 0.026 mm at positions 1 to 6,
  root mean square, and at 0.7 of the field within 0.006, 0.008, 0.009, 0.015, 0.026, 0.032 mm.
