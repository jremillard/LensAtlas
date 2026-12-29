# Zoom lens with a deformable mirror, 6.1 to 14.3 mm

- lens: US6961187B2/example-4
- source: US6961187B2
- example: Numerical data 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. A thin mirror in the front group folds the light by 90
degrees, and electrodes bend it. It focuses on near objects, so no lens has to move for that.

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
- The terms C4, C6, C8 of the deformable mirror change with the position. They are columns of the
  table in the System section.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 25, plane.

| position | object distance | d9 | d13 | d18 | C4 | C6 | C8 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | -14.38 | -2.56 | -8.2 | 0 | 0 | 0 | 2.8 | 23.655 | 18.295 |
| 2 | infinity | -6.2 | -5.24 | -13.7 | 0 | 0 | 0 | not given | not given | not given |
| 3 | infinity | -0.8 | -1.3 | -23.04 | 0 | 0 | 0 | 4.2 | 10.535 | 7.99 |
| 4 | 300 | -14.38 | -2.56 | -8.2 | -3.8497E-04 | -1.7444E-04 | -1.3688E-05 | 2.8 | 23.655 | 18.295 |
| 5 | 300 | -6.2 | -5.24 | -13.7 | -4.1117E-04 | -2.0527E-04 | -1.3655E-07 | not given | not given | not given |
| 6 | 300 | -0.8 | -1.3 | -23.04 | -4.2915E-04 | -2.1052E-04 | -1.6682E-05 | 4.2 | 10.535 | 7.99 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 28.08 | 1.5 | 1.7725 / 49.6 |  |
| 2 | sphere | 7.72 | 9.5 | air |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 5 | coordinate break |  | -5.89 |  |  |
| 6 | sphere | -12.26 | -1 | 1.7725 / 49.6 |  |
| 7 | even asphere | -6.52 | -1.23 | air |  |
| 8 | sphere | -11.87 | -5.93 | 1.7697 / 26.0 |  |
| 9 | sphere | -26.9 | d9 | air |  |
| 10 | sphere | infinity | -0.5 | air | stop |
| 11 | sphere | -19.52 | -6 | 1.6909 / 55.7 |  |
| 12 | sphere | 8.52 | -1 | 1.7927 / 37.7 |  |
| 13 | sphere | 38.37 | d13 | air |  |
| 14 | even asphere | -26.78 | -6 | 1.7135 / 53.9 |  |
| 15 | sphere | 14.55 | -0.75 | air |  |
| 16 | sphere | 18.27 | -1.22 | 1.8182 / 29.3 |  |
| 17 | sphere | -58.64 | -1.05 | 1.7454 / 51.4 |  |
| 18 | sphere | -57.48 | d18 | air |  |
| 19 | sphere | -53.58 | -6 | 1.4878 / 70.1 |  |
| 20 | even asphere | 118.63 | -0.5 | air |  |
| 21 | sphere | infinity | -1.44 | 1.5477 / 62.8 | filter |
| 22 | sphere | infinity | -0.8 | air |  |
| 23 | sphere | infinity | -0.6 | 1.5163 / 64.1 | cover glass |
| 24 | sphere | infinity | -1.34 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.84413 | 3.1018E-05 | -9.0911E-07 | 4.6008E-08 | -7.2232E-10 |
| 14 | -0.41909 | 6.8294E-05 | -1.2811E-07 | 3.4132E-08 | -5.8522E-10 |
| 20 | -7356.6 | -3.4192E-04 | -1.2533E-04 | 1.0897E-05 | -3.5236E-07 |

| term | surface 4 |
|---|---|
| K | 0 |
| x^2 y^0 | C4 |
| x^0 y^2 | C6 |
| x^2 y^1 | C8 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 24 to the paraxial image | position 1 | -1.34 | mm | 0.05 | printed | Numerical data 4 |
| image_distance_2 | distance from surface 24 to the paraxial image | position 2 | -1.34 | mm | 0.05 | printed | Numerical data 4 |
| image_distance_3 | distance from surface 24 to the paraxial image | position 3 | -1.34 | mm | 0.05 | printed | Numerical data 4 |
| f_1 | focal length (absolute value) | position 1 | 6.1 | mm | 0.1 | printed | text |
| f_3 | focal length (absolute value) | position 3 | 14.3 | mm | 0.1 | printed | text |

## Printed but not compared

- The values of the conditions (powers of the mirror, η, D).
- The curves of the aberrations in the drawings.

## Notes

- Surface 6: the patent prints the radius 12.26 without a minus sign. With it most of the light is
  lost. With -12.26 the picture is sharp at all positions, and the focal lengths are the printed
  ones.
- Positions 4 to 6: an object 300 mm away. Only the shape of the mirror changes. The table does not
  say from where the 300 mm count; surface 1 is taken.
- Surface 20: K = -7356.6 is printed so.
- Position 2: the patent gives no F-number and no field.
- Aperture: the F-number belongs to the focal length in the text, so the entrance pupil diameter is
  2.18 mm at position 1 and 3.40 mm at position 3.
- Field: the patent prints the full angles. The table has half of them, in x and in y. The vertical
  angle at position 3 is taken as printed.
- Check: a separate trace of this file with the full aperture. The light of a point meets within
  0.002, 0.009 and 0.006 mm in the middle of the picture at positions 1 to 3, and within 0.004 and
  0.006 mm or better at the edges at positions 1 and 3, root mean square. For the object at 300 mm
  it is 0.002, 0.013 and 0.015 mm at positions 4 to 6.
