# Eyepiece for a head-worn display with a folded prism, 41.4 mm, 30 x 22.72 degrees

- lens: US6760169B2/example-9
- source: US6760169B2
- example: Example 9, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 41.35
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism in front of the eye, and a small display above it. The light is thrown to and fro
inside the prism. The faces next to the eye can be flat, so that the user can look through the
prism at the world as well. By Olympus, from the patent "Prism optical element, image observation
apparatus and image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z and tilt, counted from a helper
  plane that is itself tilted. The shifts, tilts and distances here were calculated from these
  numbers.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.36), (0, -11.36), (15, 0), (15, 11.36),
  (15, -11.36).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 38.879 | air | surface 2 in the patent |
| 4 | sphere | -221.433 | 9.278 | 1.5254 / 56.25 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -106.803 | -16.330536 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -221.433 | 16.538 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | sphere | -208.964 | -13.836 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 154.685 | -7.3140872 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -15 | 0 | 0 | decenter first |
| 5 | 0 | -16.31 | 30.86 | 0 | 0 | decenter first |
| 7 | 0 | 9.241806 | -30.86 | 0 | 0 | decenter first |
| 10 | 0 | 22.393 | 20.71 | 0 | 0 | decenter first |
| 12 | 0 | 6.4463501 | -0.71 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.082 to
  0.148 mm (rms diameter).
- Focal length: the patent prints none for this example. 41.35 mm was traced with a ray close to
  the axial ray (in y it is 37.69 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
