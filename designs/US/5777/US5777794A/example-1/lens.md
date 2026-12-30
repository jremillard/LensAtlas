# Eyepiece of a head-mounted display with a back-coated mirror, field 20 degrees, example 1

- lens: US5777794A/example-1
- source: US5777794A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus, from the patent "Image display apparatus".
Light from a small flat display is turned by a half mirror at 45 degrees to a curved mirror and
comes back through the half mirror to the eye. The curved mirror is coated on the back of a lens,
so that the light passes the glass twice. That needs less curvature than a mirror in air and keeps
the picture flatter. The beam splitter is a real glass plate, 1.414 mm thick along the axis. The
table runs backwards, from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distances along the line of sight and the tilt of the half mirror. A
  positive printed tilt turns the surface counterclockwise in the drawing. The places here were
  calculated from these numbers.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm for drawings.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.533), (0, -7.533), (10, 0), (10, 7.533),
  (10, -7.533).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 50 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 0.999849 | 1.51633 / 64.15 | beam splitter, light passes through, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 13.1422866 | air | beam splitter, light passes through, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 378.543 | 5 | 1.51633 / 64.15 | surface 4 in the patent |
| 8 | sphere | -232.354 | -5 | mirror | mirror on the back of the lens, surface 5 in the patent |
| 9 | sphere | 378.543 | -18.586 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 26.7830836 | mirror | reflection at the beam splitter, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -0.999849 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -13.1422866 | 45 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 12 | 0 | 26.7830836 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.03 | printed | place of the display in the table |
| height | real image height | field (10, 0) | 11.2 | mm | 0.06 | printed | size of the display, half of 22.4 mm, in Example 1 of text.md |
| focus | distance from the half mirror to the paraxial focus | field (0, 0) | 37.877 | mm | 0.01 | printed | last distance in the table of Example 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Object: the patent does not print how far away the eye sees the picture. The display stands
  exactly in focus (within 0.001 mm) if that is 1 m in front of the eye, in all examples of this
  patent. So the light is taken to run towards a point 1000 mm behind surface 1.
- Field: 20 degrees in all across the fold (x), as printed. The other direction follows from the
  shape of the display, 16.8 x 22.4 mm.
- Stop: surface 1 is the pupil of the eye. Its diameter is not printed.
- The printed tilt of 45 degrees belongs to both faces of the plate. On the way back the light is
  reflected at the back face, 18.586 mm in front of the lens, so it does not pass the plate again.
- The plate shifts the light by a third of a millimeter. The lens and the display are left on the
  straight line through the pupil; the ray through the middle then meets the display 0.02 mm from
  its center, and the patent does not say more.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
