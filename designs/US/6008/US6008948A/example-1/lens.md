# Upright picture prism that is also a lens, freeform, 65.3 mm

- lens: US6008948A/example-1
- source: US6008948A
- example: Example 1, in text.md
- type: telescope, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 65.3
- half_field_deg: 5.4
- wavelength_um: 0.58756
- reading: AI

## Description

Two plastic prisms that fold the light and form a picture at the same time. The faces are free
curved, so the block of prisms also forms the picture. It stands in the place of the prism that
turns the picture upright in a pair of binoculars, a Schmidt prism. By Olympus, from the patent
"Prism optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as X, Y, Z and the angle alpha, from the vertex of the
  first free-form surface. A surface without them stands at the distance printed for the one
  before. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 4.365), (0, -4.365), (3.275, 0), (3.275,
  4.365), (3.275, -4.365).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 9.6081 | 1.5254 / 55.78 | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -6.6426682 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 9.9103368 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0.8526349 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 6.6417005 | 1.5254 / 55.78 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -11.4576 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 13.4245697 | mirror | mirror inside the prism, roof, taken as a plane, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 6.6417005 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 26.7034 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0024694 | -0.0036548 | -0.0015128 | -0.0036548 | -0.002609 | -0.0040864 | -0.002609 | -0.0040864 |
| x^0 y^2 | -0.012672 | -0.0016754 | 0.006563 | -0.0016754 | 0.0038047 | 0.010138 | 0.0038047 | 0.010138 |
| x^2 y^1 | -1.508300E-04 | 8.076900E-05 | 1.266000E-04 | 8.076900E-05 | 3.297800E-06 | 1.264200E-04 | 3.297800E-06 | 1.264200E-04 |
| x^0 y^3 | 1.982200E-04 | 4.313300E-05 | -1.411800E-04 | 4.313300E-05 | -2.404100E-06 | -3.116600E-04 | -2.404100E-06 | -3.116600E-04 |
| x^4 y^0 | -8.291100E-07 | 9.663600E-07 | 5.223300E-07 | 9.663600E-07 | -5.110200E-07 | 5.378900E-07 | -5.110200E-07 | 5.378900E-07 |
| x^2 y^2 | 2.263400E-05 | 3.655300E-06 | 6.814400E-06 | 3.655300E-06 |  |  |  |  |
| x^0 y^4 | 5.497600E-05 | 3.430400E-06 | 1.898200E-05 | 3.430400E-06 | 1.662100E-06 | 2.703100E-05 | 1.662100E-06 | 2.703100E-05 |
| x^4 y^1 | 7.942300E-07 | 2.091300E-07 | 1.225000E-07 | 2.091300E-07 | 4.980900E-08 | 4.931100E-09 | 4.980900E-08 | 4.931100E-09 |
| x^2 y^3 | 3.094200E-06 | 1.926500E-07 | -3.387200E-07 | 1.926500E-07 | -2.972700E-08 | 1.519000E-07 | -2.972700E-08 | 1.519000E-07 |
| x^0 y^5 | 5.646900E-06 | 1.220200E-07 | -7.829600E-07 | 1.220200E-07 | -9.636100E-08 | -8.316800E-07 | -9.636100E-08 | -8.316800E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -53.5671 | 0 | 0 | decenter first |
| 4 | 0 | -8.9989783 | -25.9453 | 0 | 0 | decenter first |
| 6 | 0 | 5.1857378 | 25.9453 | 0 | 0 | decenter first |
| 8 | 0 | -1.1550966 | 5.4643 | 0 | 0 | decenter first |
| 10 | 0 | -7.4030239 | 48.1028 | 0 | 0 | decenter first |
| 12 | 0 | 13.9044 | 67.5 | 0 | 0 | decenter first |
| 14 | 0 | -3.9241701 | -115.6028 | 0 | 0 | decenter first |
| 16 | 0 | -7.4030239 | 48.1028 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- One face of the prisms is a roof of two planes. The patent gives it as one plane, and so it is
  here. The roof only swaps left and right in the picture.
- Field: the text prints 6.55 by 8.73 degrees as "field angle". It is taken as the full angle,
  because the picture is sharp over it.
- Focal length: the patent prints none for this example. 65.3 mm was traced with a ray close to
  the axial ray (in y it is 65.4 mm).
- Check: rays were traced to the image for all fields. They meet within 0.02 to 0.04 mm (rms
  diameter).
- A face that is used more than once has a row for each pass.
- The decimal point of C_12 of one free-form surface is missing in the text (16621 x 10^-6). It is
  1.6621E-06; with it the picture is sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
