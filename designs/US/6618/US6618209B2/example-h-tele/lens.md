# Folded camera lens with two bendable mirrors, 6.49 mm, F/4.48, telephoto

- lens: US6618209B2/example-h-tele
- source: US6618209B2
- example: Example H, telephoto, in text.md
- type: camera lens, folded
- elements: 5
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.49
- f_number: 4.48
- half_field_deg: 17.1
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". Two mirrors with aspheric
shape fold the light. Both are bendable and change their shape for zooming, the lenses between
them stay in place. This is the state "telephoto" of Example H. The other states have folders of
their own, because the shape of the mirrors is different.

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
- Stop: surface 8.
- Entrance pupil diameter 1.449.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.48), (0, -10.48), (13.85, 0), (13.85,
  10.48), (13.85, -10.48).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.51633 / 64.14 | surface 1 in the patent |
| 2 | sphere | 8.4105 | 5.5 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | -175.10236 | -2.8284271 | mirror | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -3.2414 | -3.2454 | 1.883 / 40.76 | surface 4 in the patent |
| 7 | sphere | -1.5926 | -0.8213 | air | surface 5 in the patent |
| 8 | sphere | infinity | -0.2 | air | stop, surface 6 in the patent |
| 9 | sphere | -32.9618 | -7.0342 | 1.84666 / 23.78 | surface 7 in the patent |
| 10 | sphere | -11.5062 | -2.7774 | 1.51633 / 64.14 | surface 8 in the patent |
| 11 | sphere | 4.4027 | -1.8078 | air | surface 9 in the patent |
| 12 | sphere | -36.1618 | -1.2403 | 1.72916 / 54.68 | surface 10 in the patent |
| 13 | sphere | 13.6093 | -4.1642 | air | surface 11 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | even asphere | -91.42433 | 4.5398156 | mirror | surface 12 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.716800E-04 | -3.098500E-05 | 1.121900E-06 | -7.081100E-27 |
| 15 | 0 | 4.502800E-04 | -5.591600E-05 | 2.494900E-06 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -2.8284271 | -45 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 34.372 | 0 | 0 | decenter first |
| 16 | 0 | -3.105219 | 34.372 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 6.49 | mm | 0.065 | printed | text, description of the example |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (13.85, 0) | 1.6 | mm | 0.16 | printed | text, size of the image |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- The text gives a focal length of 6.49 mm. Traced with rays close to the axial ray it is 6.49 mm
  in x and 7.18 mm in y. The tilted mirrors and faces do not act the same in both directions.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.019 to
  0.090 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
