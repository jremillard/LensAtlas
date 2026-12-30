# Eyepiece for a head-worn display with a folded prism, 52.1 mm, 30 x 22.7 degrees

- lens: US5748378A/example-4
- source: US5748378A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 52.07
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism whose faces have different curves in x and y, and a small display. The light is
thrown to and fro inside the prism, so the display can sit close to the head. By Olympus, from the
patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z and tilt, counted from the point
  where surface 2 meets the axis of the pupil. That point is behind the pupil by the first
  distance of the table. Only the display is counted from the pupil itself. The shifts, tilts and
  distances here were calculated from these numbers.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 36.27 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -677.269 | 12.2117974 | 1.51633 / 64.1 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 2651.719 | -58.3363096 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 137.501 | -19.1831502 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -677.269 | 12.2117974 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 2651.719 | 10.0408925 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -57.272 | -8.459 | 0 | 0 | decenter first |
| 4 | 0 | 70.0668551 | -45.167 | 0 | 0 | decenter first |
| 6 | 0 | -14.849859 | -47.895 | 0 | 0 | decenter first |
| 8 | 0 | -17.3869247 | 93.062 | 0 | 0 | decenter first |
| 10 | 0 | 70.0668551 | -45.167 | 0 | 0 | decenter first |
| 12 | 0 | 15.6114814 | -34.91 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.67 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the pupil meets the image 0.45 mm beside the zero
  point of the image plane as the patent places it. The picture is sharp, so this may be meant:
  the display does not have to be centered on this ray.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.065 to
  0.288 mm (rms diameter).
- Focal length: the patent prints none for this example. 52.07 mm was traced with a ray close to
  the axial ray (in y it is 48.85 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
