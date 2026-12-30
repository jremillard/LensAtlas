# Eyepiece of a head-mounted display, two free-form prisms with an intermediate image, field 30 degrees, example 12

- lens: US6310736B1/example-12
- source: US6310736B1
- example: Example 12, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 11
- half_field_deg: 18.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus: two prisms with free-form faces. The prism
beside the display makes an intermediate image, and the prism beside the eye shows it to the eye
at a distance of 1 m. The light is reflected 4 times inside the prisms. The table runs from the
eye to the display. The patent also uses the same prisms the other way, as a camera or finder
objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives for each surface its shift Y and Z and its tilt from a reference plane. The
  shifts, tilts and distances here were calculated from these numbers. A positive printed tilt
  turns the surface counterclockwise in the drawing.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.56), (0, -11.56), (15, 0), (15, 11.56),
  (15, -11.56).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.08 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.6375517 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.2177119 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.2605313 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | light leaves the prism beside the eye, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 10.91 | air | reference plane, surface 6 in the patent |
| 12 | sphere | infinity | 0 | air | reference plane, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 9.53 | 1.4924 / 57.6 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -2.858129 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 4.9159655 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0.0618352 | air | light leaves the prism beside the display, surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 5.18 | air | surface 12 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.019096 | -0.018239 | -0.019096 | -0.030246 | 0.11524 | 0.016397 | 0.035295 | 0.016397 |
| x^0 y^2 | -0.0013547 | -0.0089171 | -0.0013547 | -0.017398 | 0.11446 | 0.0050103 | 0.032153 | 0.0050103 |
| x^2 y^1 | -5.621000E-04 | 1.140600E-05 | -5.621000E-04 |  |  | 0.0013889 | -2.803900E-04 | 0.0013889 |
| x^0 y^3 | -6.446100E-06 | 5.324100E-05 | -6.446100E-06 |  |  | 1.731200E-04 | -6.955600E-04 | 1.731200E-04 |
| x^4 y^0 | -1.109800E-05 | -6.325000E-06 | -1.109800E-05 |  |  | 6.373100E-04 | 1.813500E-04 | 6.373100E-04 |
| x^2 y^2 | -2.356000E-05 | -2.626700E-06 | -2.356000E-05 |  | 7.595300E-04 | 1.322500E-04 | 2.239100E-04 | 1.322500E-04 |
| x^0 y^4 | 3.376100E-08 | -3.036500E-06 | 3.376100E-08 |  |  | 2.170800E-06 | 1.913700E-06 | 2.170800E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.15 | 0.14 | 0 | 0 | decenter first |
| 4 | 0 | -7.1762463 | 26.07 | 0 | 0 | decenter first |
| 6 | 0 | 3.9685906 | -26.07 | 0 | 0 | decenter first |
| 8 | 0 | 7.9753212 | -43.76 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -12.17 | 0 | 0 | decenter first |
| 13 | 0 | 0 | 5.75 | 0 | 0 | decenter first |
| 15 | 0 | 0.64 | -61.3 | 0 | 0 | decenter first |
| 17 | 0 | -4.4833357 | -35.09 | 0 | 0 | decenter first |
| 19 | 0 | 2.0254587 | 35.09 | 0 | 0 | decenter first |
| 21 | 0 | -3.8195519 | -18.27 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.05 | printed | place of the display in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 4 mm. They meet within 0.051 to
  0.108 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.016 mm.
- The printed focal length of 11 mm stands for all 18 examples. Near the middle ray the table
  gives 12.75 mm across the fold (x) and 12.54 mm in the plane of the fold (y).
- Printed size of the display: 5.89 x 4.42 mm. The rays at the edge of the printed field meet it
  at x = -2.95 mm and at y = -2.25 and 2.23 mm, so the display is filled with some distortion.
- The patent prints the shifts of surfaces 2 to 6 from surface 1, and those of surfaces 8 to 12
  from surface 7, which stands on the middle ray behind surface 6.
- The table can be traced only if the tilt of patent surface 8 (-5.75 degrees) turns the whole
  reference plane 3, with the places and tilts of surfaces 9 to 12. With this reading the middle
  ray meets the middle of the display in all six examples 7 to 12 (to 0.02 mm). Read as the text
  says, it misses it by 0.1 to 1.1 mm.
- Misprint corrected: C_15 of FFS5 is 2.1708 x 10^-6, the text has "16^-6".
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
