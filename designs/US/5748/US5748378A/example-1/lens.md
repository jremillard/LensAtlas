# Eyepiece for a head-worn display with a folded prism, 49.4 mm, 30 x 22.7 degrees

- lens: US5748378A/example-1
- source: US5748378A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 49.42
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
| 1 | sphere | infinity | 29.686 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -1065.772 | -6.9965714 | 1.51633 / 64.1 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 4956.938 | -60.0089425 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 133.057 | 7.1783781 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -1065.772 | -6.9965714 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 4956.938 | 21.8895891 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -32.663 | -7.273 | 0 | 0 | decenter first |
| 4 | 0 | 51.0020983 | -45.834 | 0 | 0 | decenter first |
| 6 | 0 | -22.9715982 | -45.704 | 0 | 0 | decenter first |
| 8 | 0 | -32.5334799 | 91.538 | 0 | 0 | decenter first |
| 10 | 0 | 51.0020983 | -45.834 | 0 | 0 | decenter first |
| 12 | 0 | -18.8171754 | -28.134 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.033 to
  0.242 mm (rms diameter).
- Focal length: the patent prints none for this example. 49.42 mm was traced with a ray close to
  the axial ray (in y it is 48.96 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
