# Receiving lens for light signals with a freeform prism, 105.6 mm

- lens: US7113349B2/embodiment-1
- source: US7113349B2
- example: First embodiment, optical path 1, in text.md
- type: telescope, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 105.6
- half_field_deg: 0.7
- wavelength_um: 0.58756
- reading: AI

## Description

A receiving lens for light signals that go through free air, such as laser links between
buildings. A plastic prism with free curved faces gathers a wide beam of light and brings it to a
sensor. By Olympus, from the patent "Decentering optical system and optical system using the
same".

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
- Entrance pupil diameter 40.
- Fields, field angle in deg as (x, y): (0, 0), (0, 0.5), (0, -0.5), (0.5, 0), (0.5, 0.5), (0.5,
  -0.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.49 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 28.4410074 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -31.191051 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 14.5155045 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -75.9181515 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -9.9443529 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -9.658600E-04 | -0.0024676 | -9.658600E-04 | 0.0011374 | 0.02606 |
| x^0 y^2 | -0.001225 | -0.0027217 | -0.001225 | 7.732500E-04 | 0.027579 |
| x^2 y^1 | -2.726400E-05 | -9.168600E-06 | -2.726400E-05 | -1.790200E-05 | -2.361300E-04 |
| x^0 y^3 | -8.154500E-06 | -9.697000E-07 | -8.154500E-06 | -1.886500E-05 | -0.0019268 |
| x^4 y^0 |  | -1.487400E-09 |  | -1.241600E-07 | -9.052500E-05 |
| x^2 y^2 |  | 2.981500E-08 |  | 1.881800E-07 | -1.117500E-04 |
| x^0 y^4 |  | -1.254500E-08 |  | 2.033200E-07 | -1.233500E-04 |
| x^4 y^1 |  | -4.463000E-10 |  | 2.326300E-08 |  |
| x^2 y^3 |  | -5.650300E-10 |  | -8.018400E-09 |  |
| x^0 y^5 |  | 7.440600E-11 |  | 2.486900E-08 |  |
| x^6 y^0 |  | -7.480100E-12 |  | 1.714100E-10 |  |
| x^4 y^2 |  | 3.752800E-12 |  |  |  |
| x^2 y^4 |  | 8.409500E-12 |  |  |  |
| x^0 y^6 |  | 2.158900E-12 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.68 | -11.94 | 0 | 0 | decenter first |
| 4 | 0 | -12.9747946 | 28.35 | 0 | 0 | decenter first |
| 6 | 0 | -2.0867536 | -28.35 | 0 | 0 | decenter first |
| 8 | 0 | 41.3822405 | -68.64 | 0 | 0 | decenter first |
| 10 | 0 | -18.2415344 | -9.66 | 0 | 0 | decenter first |
| 12 | 0 | -1.0183542 | -2.03 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 105.6 | mm | 2.1 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 118.4 | mm | 4 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.068 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.077 to
  0.144 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- Table 1 of the patent prints F/D 2.64 in x and 2.96 in y with D = 40 mm.
- The light has a wavelength of 780 nm, where the text gives an index of 1.519 for the prism. The
  table and the printed focal lengths are for the index 1.5254 of the d line, so that is used
  here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
