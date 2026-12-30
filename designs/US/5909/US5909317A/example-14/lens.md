# Head-mounted display eyepiece, 37 degrees wide

- lens: US5909317A/example-14
- source: US5909317A
- example: Example 14
- type: headset eyepiece
- elements: 3
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 21.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a video helmet by Olympus, with a half mirror and a hollow mirror with glass in
front of it. Its strength lies in the mirror, which has no color error, and it keeps the picture
straight even when the eye moves to the side.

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.6), (0, -10.6), (18.5, 0), (18.5, 10.6),
  (18.5, -10.6), (13.5, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 1.5 | 1.4922 / 57.5 | patent surface 2 |
| 3 | sphere | infinity | 14.5 | air | patent surface 3 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 0.999849 | 1.5163 / 64.15 | patent surface 4 |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 13.1422866 | air | patent surface 5 |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 4 | 1.5163 / 64.15 | patent surface 6 |
| 10 | sphere | -140.039 | -4 | mirror | patent surface 7 |
| 11 | sphere | infinity | -18.586 | air | patent surface 8 |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 16.1036498 | mirror | patent surface 9 |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | patent surface 10, image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 6 | 0 | -0.999849 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -13.1422866 | 45 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 14 | 0 | 16.1036498 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_18_5deg | distance of the middle ray from the middle of the display, along x | field (18.5, 0) | 14.95 | mm | 0.45 | printed | text: width of the display and field angle |
| image_height_13_5deg | distance of the middle ray from the middle of the display, along x | field (13.5, 0) | 11.2 | mm | 0.34 | printed | text: width of the display and field angle |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The text says that the eye sees the picture at -1 dioptre, 1 m away. The table runs from the eye
  to the display, so the light runs towards a point 1 m behind the pupil plane.
- The light passes the half mirror, goes to the mirror with glass in front of it, comes back and
  is reflected at the back face of the half mirror. The pupil of 12 mm lets the eye move by 6 mm
  to each side.
- Traced: with a pupil of 12 mm the points on the display have rms diameters of 0.03 to 0.12 mm.
- The text gives this example with 22.4 x 16.8 mm (27 degrees wide), 29.9 x 16.8 mm (37 degrees
  wide) displays.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
