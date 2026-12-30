# Folded camera lens with 6 mirrors in one block, 5.44 mm, 56.8 x 44 degrees

- lens: US6366411B1/embodiment-5
- source: US6366411B1
- example: Embodiment 5, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.44
- half_field_deg: 34.0
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block: a piece of glass or plastic with a curved face where the light goes
in, one flat and five curved mirrors that throw it to and fro inside, and a curved face where it
goes out. The mirrors are tilted and have no axis of symmetry, only a plane. The flat mirror comes
first and turns the light sideways, so the block is thin. By Canon, from the patent "Reflecting
type optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and two angles, all from the middle of the
  stop. The angle turns counterclockwise, from z towards +y. The shifts, tilts and distances here
  were calculated from these numbers.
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 28.4), (0, -28.4), (22, 0), (22, 28.4), (22,
  -28.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.5 | air | stop, surface 1 in the patent |
| 2 | sphere | 9 | 2.88 | 1.5831 / 30.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -5.7417071 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 9.1074021 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -7.079937 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 8.9310153 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -8.6632379 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | off-axis conic | infinity | 7.0845227 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | -20.232 | 0.1 | 1.5831 / 30.2 | surface 9 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 8 | surface 10 | surface 14 |
|---|---|---|---|---|
| a | 38.2478 | 4.33006 | 7.06881 | -44.2534 |
| b | 7.66525 | -11.3123 | -28.6427 | 10.8452 |
| t (deg) | -33.7224 | 48.5692 | 23.5496 | 2.4866 |
| x^2 y^1 | 5.743810E-04 | 0.0156506 | 0.00190803 | 0.00195331 |
| x^0 y^3 | 7.791710E-04 | 0.00137457 | 2.204240E-04 | -5.933540E-04 |
| x^4 y^0 | -2.037340E-04 | 5.756940E-04 | 6.556530E-05 | -6.801910E-05 |
| x^2 y^2 | -3.684950E-04 | -3.755140E-04 | -2.209100E-05 | -2.463640E-04 |
| x^0 y^4 | -1.107310E-04 | -4.944220E-04 | -2.453840E-05 | -2.520410E-05 |

| term | surface 12 |
|---|---|
| K | 0 |
| x^2 y^1 | 0.00200682 |
| x^0 y^3 | -0.00125739 |
| x^4 y^0 | 2.828910E-05 |
| x^2 y^2 | -1.621190E-04 |
| x^0 y^4 | 6.217210E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 5 | -5.7417071 | 0 | 30.3735284 | 40.7858962 | -20.9490784 | decenter first |
| 7 | 0 | -3.7705473 | -17.93 | 0 | 0 | decenter first |
| 9 | 0 | -6.0446416 | -20.48 | 0 | 0 | decenter first |
| 11 | 0 | -3.2511175 | -10 | 0 | 0 | decenter first |
| 13 | 0 | -4.9978804 | -2.05 | 0 | 0 | decenter first |
| 15 | 0 | -3.758981 | 27.95 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 28.4) and (0, -28.4) | 2.0 | mm | 0.15 | printed | data of the embodiment, image size |
| height_x | image height in x | (22, 0) | 1.5 | mm | 0.1 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints b of surface R8 as 1.68452e+01. With it the picture is not sharp (0.5 mm).
  With 1.08452e+01 it is, and has the printed size, so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.033 to
  0.064 mm (rms diameter).
- Focal length: the patent prints none for it. 5.44 mm was traced with a ray close to the middle
  ray (in y it is 6.23 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
