# Folded camera lens with freeform prism, 9.14 mm, F/5.2

- lens: US6249391B1/example-12
- source: US6249391B1
- example: Example 12, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 9.14
- f_number: 5.2
- half_field_deg: 26.8
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. One prism does all the work, behind the
stop. By Olympus, from the patent "Image-forming optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.758.
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.59), (0, -22.59), (16.05, 0), (16.05,
  22.59), (16.05, -22.59).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.94 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 12.6299392 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -7.2747889 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 11.8808432 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -3.8948803 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -0.4905328 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.079211 | -0.011469 | 0.011485 | 0.0058635 | -0.017625 |
| x^0 y^2 | -0.10146 | -0.013911 | 0.0057073 | 0.0069275 | 0.037708 |
| x^2 y^1 | 0.0024534 | 2.611400E-04 | 4.734400E-04 | 0.0010101 | 0.0022953 |
| x^0 y^3 | -0.0020643 | -2.375300E-04 | -1.255300E-04 | 4.064000E-05 | 0.0013909 |
| x^4 y^0 | -9.311400E-04 | -1.885000E-06 | 5.843600E-06 | 2.576100E-05 | -6.189300E-05 |
| x^2 y^2 | -0.0024386 | 7.907600E-06 | 5.934500E-06 | 5.065300E-06 | -4.346900E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0.36 | 0 | 0 | decenter first |
| 4 | 0 | 0.0493567 | -19.12 | 0 | 0 | decenter first |
| 6 | 0 | -2.4822663 | -50.5 | 0 | 0 | decenter first |
| 8 | 0 | 7.3111193 | 13.33 | 0 | 0 | decenter first |
| 10 | 0 | 3.8848947 | 49.4 | 0 | 0 | decenter first |
| 12 | 0 | -0.0646342 | -6.81 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 9.14 | mm | 0.091 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 9.54 | mm | 0.1 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (16.05, 0) | 2.53 | mm | 0.13 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 22.59) | 3.66 | mm | 0.29 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.013 to
  0.051 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- Entrance pupil: the patent prints only F/5.2. The diameter is the focal length in x divided by
  it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
