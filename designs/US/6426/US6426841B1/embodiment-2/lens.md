# Folded camera lens with 4 mirrors in one block, 3.82 mm, 52.6 x 40.6 degrees

- lens: US6426841B1/embodiment-2
- source: US6426841B1
- example: Embodiment 2, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block: a piece of glass or plastic with a curved face where the light goes
in, four curved mirrors that throw it to and fro inside, and a curved face where it goes out. The
mirrors are tilted and have no axis of symmetry, only a plane. The first face carries a thin layer
of plastic with an aspheric surface. By Canon, from the patent "Optical apparatus".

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
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives a surface as z = A/B + the sum of C_mn, with C_02 for y²,
  C_21 for x²y and so on (the first number is the power of x, the second that of y).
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
- Entrance pupil diameter 1.6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26.3), (0, -26.3), (20.3, 0), (20.3, 26.3),
  (20.3, -26.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.5 | air | stop, surface 1 in the patent |
| 2 | off-axis conic | infinity | 1 | 1.49171 / 57.4 | surface 2 in the patent |
| 3 | sphere | 16.956 | 7.5 | 1.62 / 60.3 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.064815 | mirror | mirror inside the prism, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.6601943 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -6.5075 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 6.3441545 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 22.054 | 8 | air | surface 8 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 |
|---|---|
| a | 16.8198 |
| b | 16.8198 |
| t (deg) | 0 |
| x^4 y^0 | -0.00163283 |
| x^2 y^2 | -0.00326566 |
| x^0 y^4 | -0.00163283 |
| x^6 y^0 | 6.881920E-05 |
| x^4 y^2 | 2.064580E-04 |
| x^2 y^4 | 2.064580E-04 |
| x^0 y^6 | 6.881920E-05 |

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0200057 | 0.0233195 | 0.0929122 | 0.040554 |
| x^0 y^2 | -0.0260847 | 0.00196297 | 0.0112434 | 0.0271719 |
| x^2 y^1 | -4.116350E-04 | -6.788660E-06 | 0.0097918 | 1.827600E-04 |
| x^0 y^3 | 1.823480E-04 | 0.00134065 | 0.00227794 | 2.437050E-04 |
| x^4 y^0 | 3.886250E-05 | 2.000890E-04 | 0.0027831 | 7.328260E-05 |
| x^2 y^2 | -5.937680E-05 | 3.501500E-05 | 0.00185006 | 9.853870E-05 |
| x^0 y^4 | -5.365810E-05 | -1.126590E-04 | 3.174920E-04 | 3.173640E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 6 | 0 | -4.2248822 | 15 | 0 | 0 | decenter first |
| 8 | 0 | -6.427832 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -5.4629794 | -15 | 0 | 0 | decenter first |
| 12 | 0 | -2.9583278 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 26.3) and (0, -26.3) | 1.8 | mm | 0.09 | printed | data of the embodiment, image size |
| height_x | image height in x | (20.3, 0) | 1.35 | mm | 0.068 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.013 to
  0.033 mm (rms diameter).
- Focal length: the patent prints none for it. 3.82 mm was traced with a ray close to the middle
  ray (in y it is 4.19 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
