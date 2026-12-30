# Folded camera lens with two bendable mirrors, 40 mm, F/3.08, wide angle

- lens: US6618209B2/example-l-wide
- source: US6618209B2
- example: Example L, wide angle, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 3.08
- half_field_deg: 4.0
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". Two bendable mirrors in front
work like a small telescope and change their shape and place for zooming. In the prescription the
light goes back and forth on one axis, since the patent gives no tilts. This is the state "wide
angle" of Example L. The other states have folders of their own, because the shape of the mirrors
is different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the light and the tilt of each mirror. The axis is turned by
  twice the tilt at a mirror. The tilts and distances here were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 12.99.
- Fields, field angle in deg as (x, y): (0, 0), (0, 2.4), (0, -2.4), (3.2, 0), (3.2, 2.4), (3.2,
  -2.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17 | air | stop, surface 1 in the patent |
| 2 | even asphere | -56.07 | -13.268 | mirror | surface 2 in the patent |
| 3 | even asphere | -83.86 | 15 | mirror | surface 3 in the patent |
| 4 | sphere | 10.17 | 1.8 | 1.5713 / 52.9 | surface 4 in the patent |
| 5 | sphere | -9.11 | 1 | 1.7725 / 49.6 | surface 5 in the patent |
| 6 | sphere | 18.98 | 5 | air | surface 6 in the patent |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.66587 | 1.401600E-06 | 5.484100E-09 | -7.204500E-11 | 4.859900E-13 |
| 3 | -24.76 | 1.523300E-05 | 3.390700E-07 | -2.801200E-08 | 8.095700E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 40.0 | mm | 0.4 | printed | text, description of the example |
| f_y | focal length in y | the same in y | 40.0 | mm | 0.4 | printed | text, description of the example |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (3.2, 0) | 2.24 | mm | 0.18 | printed | text, size of the image |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- The patent prints 5.000 for the last distance d3 at the wide angle end. With it the image is 5
  mm out of focus. With 10.000 the rays meet within 0.001 mm on the axis, and the size of the
  picture fits, so this is used. The telephoto position is left out: there a second number seems
  to be wrong.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.001 to
  0.064 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
