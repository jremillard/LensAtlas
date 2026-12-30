# Eyepiece of a head-mounted display, two free-form prisms with an intermediate image, field 30 degrees, example 9

- lens: US6310736B1/example-9
- source: US6310736B1
- example: Example 9, in text.md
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
| 1 | sphere | infinity | 28.13 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.9504013 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.2917655 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 4.6216369 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | light leaves the prism beside the eye, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 12.03 | air | reference plane, surface 6 in the patent |
| 12 | sphere | infinity | 0 | air | reference plane, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 9.04 | 1.4924 / 57.6 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -2.6201918 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 4.4903133 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0.0083979 | air | light leaves the prism beside the display, surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 6.23 | air | surface 12 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0070727 | -0.014125 | -0.0070727 | -0.014184 | 0.089892 | 0.0054587 | 0.029628 | 0.0054587 |
| x^0 y^2 | -0.0049587 | -0.011427 | -0.0049587 | -0.034193 | 0.076715 | 0.0014111 | 0.025278 | 0.0014111 |
| x^2 y^1 | -5.147000E-05 | -5.896800E-07 | -5.147000E-05 |  |  | -0.0011974 | -4.945500E-04 | -0.0011974 |
| x^0 y^3 | -4.304500E-05 | -9.152200E-06 | -4.304500E-05 |  |  | -2.357700E-04 | -2.913300E-04 | -2.357700E-04 |
| x^4 y^0 | 5.560500E-06 | -1.126900E-06 | 5.560500E-06 |  |  | 2.103400E-04 | 6.653800E-05 | 2.103400E-04 |
| x^2 y^2 | -7.139600E-07 | -6.254100E-06 | -7.139600E-07 | 2.407800E-04 |  | 1.678400E-04 | 4.367500E-05 | 1.678400E-04 |
| x^0 y^4 | 1.062700E-06 | 1.373300E-06 | 1.062700E-06 |  |  | 1.920700E-05 | -8.536600E-06 | 1.920700E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.27 | -1.22 | 0 | 0 | decenter first |
| 4 | 0 | -8.498619 | 28.59 | 0 | 0 | decenter first |
| 6 | 0 | 4.6148559 | -28.59 | 0 | 0 | decenter first |
| 8 | 0 | 6.6030957 | -51.95 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -4.59 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -6.85 | 0 | 0 | decenter first |
| 15 | 0 | -0.73 | 62.57 | 0 | 0 | decenter first |
| 17 | 0 | 4.1991184 | 33.16 | 0 | 0 | decenter first |
| 19 | 0 | -2.0820871 | -33.16 | 0 | 0 | decenter first |
| 21 | 0 | 3.8150399 | 12.35 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.05 | printed | place of the display in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 4 mm. They meet within 0.071 to
  0.150 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.006 mm.
- The printed focal length of 11 mm stands for all 18 examples. Near the middle ray the table
  gives 11.93 mm across the fold (x) and 12.15 mm in the plane of the fold (y).
- Printed size of the display: 5.89 x 4.42 mm. The rays at the edge of the printed field meet it
  at x = -2.94 mm and at y = -2.39 and 2.34 mm, so the display is filled with some distortion.
- The patent prints the shifts of surfaces 2 to 6 from surface 1, and those of surfaces 8 to 12
  from surface 7, which stands on the middle ray behind surface 6.
- The table can be traced only if the tilt of patent surface 8 (6.85 degrees) turns the whole
  reference plane 3, with the places and tilts of surfaces 9 to 12. With this reading the middle
  ray meets the middle of the display in all six examples 7 to 12 (to 0.02 mm). Read as the text
  says, it misses it by 0.1 to 1.1 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
