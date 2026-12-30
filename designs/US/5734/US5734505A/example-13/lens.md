# Eyepiece of a head-mounted display, two tilted half mirrors, field 40 degrees, example 13

- lens: US5734505A/example-13
- source: US5734505A
- example: Example 13, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 6.67
- half_field_deg: 20.0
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
- Entrance pupil diameter 5.997.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, 20), (0, -10), (0, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 14.683 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 253.7238 | 16.829269 | 1.5866 / 42.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -81.4263 | 7.2354592 | 1.8033 / 36.3 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 117.5685 | 7.3977496 | 1.7699 / 43.1 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -72.5103 | -7.3289957 | mirror | mirror inside the prism, half mirror, second one from the eye, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 117.5685 | -8.9790622 | 1.8033 / 36.3 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -81.4263 | 7.2354592 | mirror | mirror inside the prism, half mirror, first one from the eye, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 117.5685 | 7.3977496 | 1.7699 / 43.1 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -72.5103 | 6.0865752 | 1.8052 / 25.4 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | -80.0649 | 21.8300934 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 36.795 | 0 | 0 | decenter first |
| 4 | 0 | 12.5876114 | -73.287 | 0 | 0 | decenter first |
| 6 | 0 | -5.3523949 | 32.583 | 0 | 0 | decenter first |
| 8 | 0 | -0.5054954 | -4.826 | 0 | 0 | decenter first |
| 10 | 0 | 1.1260762 | 4.826 | 0 | 0 | decenter first |
| 12 | 0 | 0.6135481 | -32.583 | 0 | 0 | decenter first |
| 14 | 0 | -5.3523949 | 32.583 | 0 | 0 | decenter first |
| 16 | 0 | -0.5054954 | -4.826 | 0 | 0 | decenter first |
| 18 | 0 | -0.9351824 | -15.954 | 0 | 0 | decenter first |
| 20 | 0 | 16.7696735 | -65.311 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.02 | printed | place of the image surface in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil. They meet within 0.014 to 0.035
  mm (rms diameter).
- The patent gives a focal length of 40 mm for every example. Near the middle ray the table gives
  48.8 mm across the fold (x) and 46.7 mm in the plane of the fold (y).
- Printed field: 40 degrees in all, in the plane of the fold (y). The other direction is not
  printed.
- The table prints the glass 1.8033 / 36.3 for surface 8. It is the third lens, 1.7699 / 43.1.
  With it the middle ray meets the picture to 0.002 mm, with the printed one it is 0.08 mm off.
- The table prints the tilt of surface 2 as -36795, without its decimal point: -36.795.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
