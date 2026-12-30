# Camera lens with two freeform prisms, 5 mm

- lens: US7515194B2/embodiment-2
- source: US7515194B2
- example: Second embodiment, numerical data 2, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.92
- f_number: 2.62
- half_field_deg: 30.79
- wavelength_um: 0.58756
- reading: AI

## Description

A flat camera lens by Olympus from the patent "Image pickup optical system". One prism in front of
the stop and one behind it fold the light. All their faces are free curved faces without an axis of
rotation. The cone of light is wider in x than in y: the F-number is 2.62 in x and 3.29 in y.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, measured from surface 1.
  The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C2 (x), C3 (y), C4 (x²), C5 (xy), C6 (y²),
  C7 (x³), C8 (x²y), C10 (y³), C11 (x⁴) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 10, a circle of 1.44 diameter.
- Entrance pupil diameter 1.875. This is in x. In y it is 1.5. Rays are aimed at the stop, which
  cuts the light to this ellipse.
- Fields, field angle in deg as (x, y): (0, 0), (25.5, 0), (0, 19.65), (0, -19.65), (25.5, 19.65),
  (25.5, -19.65).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane, 4.48 wide in x and 3.36 in y.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.4950 / 65 | cover glass, surface 1 in the patent |
| 2 | sphere | infinity | 0.97 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 3.0398702 | 1.5753 / 33.5 | entrance of the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -2.3644821 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.4039603 | air | exit of the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0.3306022 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 5.5756897 | 1.5254 / 55.8 | entrance of the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2.8134933 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 3.8030493 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0.5035868 | air | exit of the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.034355 | -0.0062934 | 0.02539 | -0.11067 | 0.029945 | 0.025046 | 0.016177 |
| x^0 y^2 | 0.069006 | 0.016149 | 0.042532 | 0.066993 | 0.028616 | 0.0028882 | -0.095172 |
| x^2 y^1 | -0.0016647 | -0.001519 | -0.0028008 | 0.0058855 | 3.979000E-04 | -0.0010081 | 0.0051221 |
| x^0 y^3 | -9.590500E-04 | 9.008000E-04 | 0.0061484 | 0.0025677 | 3.067600E-05 | 1.822600E-05 | -0.0033968 |
| x^4 y^0 | 3.489900E-04 | 6.504900E-05 | -0.0043925 | -0.0072179 | 5.426300E-05 | 3.786700E-05 | 8.813100E-04 |
| x^2 y^2 | 4.632900E-04 | -4.852700E-04 | 0.018932 | 0.014657 | 2.727800E-04 | -1.873300E-04 | 0.010236 |
| x^0 y^4 | 2.442300E-04 | 4.574100E-07 | -1.001200E-04 | -9.966800E-04 | 9.366900E-05 | -1.918000E-04 | 0.0058424 |
| x^4 y^1 | 1.299700E-06 | 2.861100E-05 | 0 | 0 | 5.845900E-06 | 1.003600E-06 | 8.134900E-04 |
| x^2 y^3 | 4.235000E-05 | -6.060000E-05 | 0 | 0 | 9.247400E-07 | 1.652300E-05 | 0.0027593 |
| x^0 y^5 | 1.169700E-07 | -1.492100E-06 | 0 | 0 | -8.165900E-06 | 1.673000E-05 | 0.0011962 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -1.34 | 0 | 0 | decenter first |
| 5 | 0 | -0.0410995 | 42.41 | 0 | 0 | decenter first |
| 7 | 0 | 2.1044773 | -136.71 | 0 | 0 | decenter first |
| 9 | 0 | 0.0203985 | 4.92 | 0 | 0 | decenter first |
| 11 | 0 | 0.0458493 | -5.16 | 0 | 0 | decenter first |
| 13 | 0 | 0.1596366 | -160.74 | 0 | 0 | decenter first |
| 15 | 0 | -1.0679211 | -127.86 | 0 | 0 | decenter first |
| 17 | 0 | -2.3138962 | 31.39 | 0 | 0 | decenter first |
| 19 | 0 | 0.0005909 | -6.91 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length in x, from a ray close to the middle ray | (0, 0) | 4.92 | mm | 0.05 | printed | table 1 in text.md |
| fy | focal length in y, from a ray close to the middle ray | (0, 0) | 4.93 | mm | 0.05 | printed | table 1 in text.md |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |
| height | place in x where the ray through the middle of the stop meets the image | (25.5, 0) | 2.24 | mm | 0.02 | printed | half the width of the picture, numerical data 2 in text.md |

## Printed but not compared

- Focal lengths of the front unit and conditions (1) and (2): in table 1 of text.md.

## Notes

- Check: rays through the whole stop were traced to the image for all six fields. They meet within
  0.0024 to 0.0089 mm (rms diameter).
- The light must be aimed at the stop: the beam in front of the lens is an ellipse of 1.87 by 1.5
  mm, printed in the patent as 1.875 by 1.5 mm.
- The numbers were read by a program from the text of the patent and traced before they were taken.
