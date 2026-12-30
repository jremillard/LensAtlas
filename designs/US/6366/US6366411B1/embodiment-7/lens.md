# Folded camera lens with 4 mirrors in air, 4.41 mm, 52 x 40 degrees

- lens: US6366411B1/embodiment-7
- source: US6366411B1
- example: Embodiment 7, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

Four curved mirrors in air, the inner walls of one hollow block, with a small lens in front and
another one behind. The mirrors are tilted and have no axis of symmetry, only a plane. The two
lenses close the block, so no dust gets onto the mirrors. By Canon, from the patent "Reflecting
type optical system".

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
- Entrance pupil diameter 2.5.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26), (0, -26), (20, 0), (20, 26), (20, -26).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3.39 | air | stop, surface 1 in the patent |
| 2 | sphere | -4.933 | 2.21 | 1.755 / 52.32 | surface 2 in the patent |
| 3 | sphere | -5.275 | 8.75 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | -12.0162792 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | off-axis conic | infinity | 8.8174602 | mirror | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | off-axis conic | infinity | -10.9577103 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | off-axis conic | infinity | 7.5774863 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 10.191 | 3.9679713 | 1.755 / 52.32 | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -48.967 | 6.7882517 | air | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| a | -21.6731 | -4.96405 | -12.7294 | 3.73721 |
| b | -16.8559 | 8.3143 | 211.554 | -3.91247 |
| t (deg) | 24.5932 | -42.1818 | -24.0317 | -29.5187 |
| x^2 y^1 | 8.033250E-05 | 6.811270E-04 | 5.461140E-05 | 5.031520E-04 |
| x^0 y^3 | -6.140920E-05 | -2.111600E-04 | 6.893430E-05 | 4.496260E-04 |
| x^4 y^0 | -9.725650E-06 | -5.407510E-04 | -2.502250E-05 | -4.952960E-05 |
| x^2 y^2 | 3.747790E-05 | 1.982540E-04 | -1.469120E-05 | -7.236460E-05 |
| x^0 y^4 | -3.451690E-06 | 4.719780E-06 | -5.723500E-06 | -7.698600E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -23.67 | 0 | 0 | decenter first |
| 6 | 0 | -5.2691207 | 18.32 | 0 | 0 | decenter first |
| 8 | 0 | -7.9467538 | 18 | 0 | 0 | decenter first |
| 10 | 0 | -4.8780923 | 6 | 0 | 0 | decenter first |
| 12 | 0 | -4.3766427 | 30 | 0 | 0 | decenter first |
| 14 | 0 | -0.0019556 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0062691 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 26) and (0, -26) | 2.0 | mm | 0.1 | printed | data of the embodiment, image size |
| height_x | image height in x | (20, 0) | 1.5 | mm | 0.075 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.048 to
  0.098 mm (rms diameter).
- Focal length: the patent prints none for it. 4.41 mm was traced with a ray close to the middle
  ray (in y it is 4.50 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
