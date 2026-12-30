# Eyepiece for a head-worn display with a folded prism, 41.3 mm, 40 x 30.5 degrees

- lens: US5940218A/example-10
- source: US5940218A
- example: Example 10, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 41.34
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism whose faces have different curves in x and y, and a small display. The light is
thrown to and fro inside the prism, so the display can sit close to the head. By Olympus, from the
patent "Optical system and optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z from surface 1 and tilt. Where it
  gives no Z, the distance behind the surface before counts along the axis of the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.25), (0, -15.25), (20, 0), (20, 15.25),
  (20, -15.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.657 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 122.705 | -17.6154788 | 1.5422 / 65.21 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 1482.183 | -33.3615867 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 118.749 | 42.9078676 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 1482.183 | 3.2158345 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 1540.704 | 7.041 | 1.62 / 36.3 | surface 6 in the patent |
| 12 | sphere | 148.781 | 16.5184775 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 11.498 | 1.01 | 0 | 0 | decenter first |
| 4 | 0 | 18.366347 | -51.01 | 0 | 0 | decenter first |
| 6 | 0 | -34.3418908 | -19.49 | 0 | 0 | decenter first |
| 8 | 0 | 21.2432538 | 19.49 | 0 | 0 | decenter first |
| 10 | 0 | -19.7833188 | 0.08 | 0 | 0 | decenter first |
| 13 | 0 | -27.9960555 | -33.4 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.041 to
  0.107 mm (rms diameter).
- Focal length: the patent prints none for this example. 41.34 mm was traced with a ray close to
  the axial ray (in y it is 40.51 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
