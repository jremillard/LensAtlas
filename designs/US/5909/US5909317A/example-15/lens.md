# Head-mounted display eyepiece, 60 degrees wide

- lens: US5909317A/example-15
- source: US5909317A
- example: Example 15
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 33.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a video helmet by Olympus, with a glass cube with a half mirror inside and a
hollow mirror on its side. Its strength lies in the mirror, which has no color error, and it keeps
the picture straight even when the eye moves to the side.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the thicknesses along the light and the tilt of the half mirror. The places
  after the mirrors were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18), (0, -18), (30, 0), (30, 18), (30, -18),
  (11, 0), (23, 0), (13.5, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 11.25 | 1.5254 / 56.26 | patent surface 2 |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -9.0156115 | mirror | patent surface 3 |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 77.2112 | 23.75 | mirror | patent surface 4 |
| 7 | even asphere | 681.3345 | 8.46 | air | patent surface 5 |
| 8 | sphere | infinity | 1.02 | 1.51633 / 64.15 | patent surface 6 |
| 9 | sphere | infinity |  |  | patent surface 7, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 4.764700E-05 | -9.986200E-08 | 9.700000E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -9.0156115 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_30deg | distance of the middle ray from the middle of the display, along x | field (30, 0) | 14.95 | mm | 0.45 | printed | text: width of the display and field angle |
| image_height_11deg | distance of the middle ray from the middle of the display, along x | field (11, 0) | 5.08 | mm | 0.15 | printed | text: width of the display and field angle |
| image_height_23deg | distance of the middle ray from the middle of the display, along x | field (23, 0) | 11.2 | mm | 0.34 | printed | text: width of the display and field angle |
| image_height_13_5deg | distance of the middle ray from the middle of the display, along x | field (13.5, 0) | 6.3 | mm | 0.19 | printed | text: width of the display and field angle |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The text says that the eye sees the picture at -1 dioptre, 1 m away. The table runs from the eye
  to the display, so the light runs towards a point 1 m behind the pupil plane.
- The light runs through the cube, is reflected at the diagonal face, goes to the hollow mirror on
  one side and back through the diagonal face to the display on the other side.
- Traced: with a pupil of 4 mm the points on the display have rms diameters of 0.00 to 0.40 mm.
  For the biggest display the text itself names a larger distortion.
- The text gives this example with 10.16 x 7.62 mm (22 degrees wide), 22.4 x 16.8 mm (46 degrees
  wide), 29.9 x 16.8 mm (60 degrees wide), 12.6 x 16.8 mm (27 degrees wide) displays.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
