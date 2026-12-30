# Folded camera lens with 5 mirrors in one block, 3.28 mm, 63.4 x 49.6 degrees

- lens: US6366411B1/embodiment-2
- source: US6366411B1
- example: Embodiment 2, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- half_field_deg: 37.6
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block: a piece of glass or plastic with a curved face where the light goes
in, five curved mirrors that throw it to and fro inside, and a curved face where it goes out. The
mirrors are tilted and have no axis of symmetry, only a plane. By Canon, from the patent
"Reflecting type optical system".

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
- Entrance pupil diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 31.7), (0, -31.7), (24.8, 0), (24.8, 31.7),
  (24.8, -31.7).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.82 | air | stop, surface 1 in the patent |
| 2 | sphere | -7.648 | 7.48 | 1.5831 / 30.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -9.344378 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 7.7313303 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -8.4636081 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 8.2657349 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | off-axis conic | infinity | -7.2308814 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | 10.757 | -3.68 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 |
|---|---|---|---|---|
| a | -10.9716 | -2.34468 | -6.11985 | -21.1332 |
| b | -12.539 | 4.88786 | 17.0396 | -1313.15 |
| t (deg) | 21.5145 | -35.6094 | -21.7033 | 1.70335 |
| x^2 y^1 | -1.219620E-04 | -0.00745433 | -0.00107985 | -0.00111374 |
| x^0 y^3 | 6.871520E-05 | -0.00448049 | -3.234670E-04 | 8.291450E-05 |
| x^4 y^0 | 4.955880E-05 | -8.280240E-04 | -1.219080E-04 | -2.917110E-05 |
| x^2 y^2 | 1.021730E-04 | 0.00209229 | -1.746890E-04 | -5.283300E-05 |
| x^0 y^4 | 3.592090E-05 | 0.00181003 | -3.702490E-05 | -2.505220E-05 |

| term | surface 10 |
|---|---|
| K | 0 |
| x^2 y^1 | -3.739630E-04 |
| x^0 y^3 | 0.00110097 |
| x^4 y^0 | -1.742910E-04 |
| x^2 y^2 | -3.221520E-04 |
| x^0 y^4 | -1.595960E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18.49 | 0 | 0 | decenter first |
| 5 | 0 | -3.1280026 | 15.26 | 0 | 0 | decenter first |
| 7 | 0 | -5.1638195 | 15.78 | 0 | 0 | decenter first |
| 9 | 0 | -2.7548935 | 10.36 | 0 | 0 | decenter first |
| 11 | 0 | -4.4535858 | 2.72 | 0 | 0 | decenter first |
| 13 | 0 | -3.4691143 | -25.63 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 31.7) and (0, -31.7) | 2.0 | mm | 0.1 | printed | data of the embodiment, image size |
| height_x | image height in x | (24.8, 0) | 1.5 | mm | 0.075 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.011 to
  0.041 mm (rms diameter).
- Focal length: the patent prints none for it. 3.28 mm was traced with a ray close to the middle
  ray (in y it is 3.24 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
