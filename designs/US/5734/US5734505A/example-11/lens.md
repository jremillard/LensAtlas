# Eyepiece of a head-mounted display, two tilted half mirrors, field 60 degrees, example 11

- lens: US5734505A/example-11
- source: US5734505A
- example: Example 11, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 4
- half_field_deg: 30.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. Two tilted, curved half mirrors fold the
light twice between the eye and a small tilted display, which sits low or high in front of the
face. The table runs from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distances along the line of sight, and for each surface its tilt against
  that line and its shift Y from it. The shifts, tilts and distances here were calculated from
  these numbers. A positive printed tilt turns the surface counterclockwise in the drawing.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (15, 0), (30, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.518 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 4.5549153 | 1.6779 / 55.3 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -88.9051 | 1.2444345 | 1.8052 / 25.4 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -170.628 | 9.28332 | 1.6779 / 55.3 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -69.0192 | -9.9487583 | mirror | mirror inside the prism, half mirror, second one from the eye, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -170.628 | -1.2229356 | 1.8052 / 25.4 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -88.9051 | 1.2444345 | mirror | mirror inside the prism, half mirror, first one from the eye, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -170.628 | 9.28332 | 1.6779 / 55.3 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -69.0192 | 5.0297776 | 1.686 / 49.1 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | -85.0914 | 15.1893596 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -13.12 | 0 | 0 | decenter first |
| 4 | 0 | -1.0616382 | -5.478 | 0 | 0 | decenter first |
| 6 | 0 | -0.4187501 | -2.747 | 0 | 0 | decenter first |
| 8 | 0 | -3.6278172 | 17.878 | 0 | 0 | decenter first |
| 10 | 0 | 0.6027408 | -17.878 | 0 | 0 | decenter first |
| 12 | 0 | 0.4779095 | 2.747 | 0 | 0 | decenter first |
| 14 | 0 | -0.4187501 | -2.747 | 0 | 0 | decenter first |
| 16 | 0 | -3.6278172 | 17.878 | 0 | 0 | decenter first |
| 18 | 0 | -0.3047267 | -9.762 | 0 | 0 | decenter first |
| 20 | 0 | 18.8656459 | -32.166 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.02 | printed | place of the image surface in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil. They meet within 0.107 to 0.113
  mm (rms diameter).
- The patent gives a focal length of 40 mm for every example. Near the middle ray the table gives
  38.2 mm across the fold (x) and 38.0 mm in the plane of the fold (y).
- Printed field: 60 degrees in all, in the direction across the fold (x). The other direction is
  not printed.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
