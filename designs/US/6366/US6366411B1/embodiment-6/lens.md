# Folded camera lens with 4 mirrors in air, 3.5 mm, 52 x 40 degrees

- lens: US6366411B1/embodiment-6
- source: US6366411B1
- example: Embodiment 6, in text.md
- type: camera lens, folded
- elements: 0
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

Four curved mirrors in air throw the light to and fro and form a picture. They are the inner walls
of one hollow block. They are tilted and have no axis of symmetry, only a plane. There is no glass
at all, so there is no color error. By Canon, from the patent "Reflecting type optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from the middle of the stop. The angle turns counterclockwise, from z towards +y. The shifts,
  tilts and distances here were calculated from these numbers.
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26), (0, -26), (20, 0), (20, 26), (20, -26).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12.39 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | off-axis conic | infinity | -11.4225542 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | 7.6393097 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | off-axis conic | infinity | -9.7856975 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | off-axis conic | infinity | 6.4544623 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| a | -12.7078 | -8.00318 | -12.8016 | 12.6067 |
| b | -16.1563 | 19.4833 | -117.328 | 282.424 |
| t (deg) | 34.3678 | -65.7313 | -41.1271 | 0.414909 |
| x^2 y^1 | 1.680090E-04 | 0.00202373 | -3.518580E-04 | 2.829910E-04 |
| x^0 y^3 | -9.191400E-05 | -9.878750E-04 | 6.048870E-04 | 3.028020E-05 |
| x^4 y^0 | 9.643280E-05 | 0.00356041 | -2.250940E-05 | -1.082830E-04 |
| x^2 y^2 | 4.771700E-05 | 7.575810E-05 | 2.771070E-05 | -6.808140E-05 |
| x^0 y^4 | 1.320750E-05 | 1.554910E-04 | 1.692120E-04 | 2.963060E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -24.93 | 0 | 0 | decenter first |
| 4 | 0 | -5.3100429 | 20.06 | 0 | 0 | decenter first |
| 6 | 0 | -7.6361082 | 20 | 0 | 0 | decenter first |
| 8 | 0 | -4.5726715 | 16.95 | 0 | 0 | decenter first |
| 10 | 0 | -5.7972076 | 41.95 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 26) and (0, -26) | 2.0 | mm | 0.1 | printed | data of the embodiment, image size |
| height_x | image height in x | (20, 0) | 1.5 | mm | 0.075 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Read by meaning, because the text of the patent is damaged there: a of surface R5 is printed as
  1.26067e+91 and is read as 1.26067e+01; t of surface R5 is printed as 4.14909e-.theta.01 and is
  read as 4.14909e-01.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.089 to
  0.223 mm (rms diameter).
- Focal length: the patent prints none for it. 3.5 mm was traced with a ray close to the middle
  ray (in y it is 3.97 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
