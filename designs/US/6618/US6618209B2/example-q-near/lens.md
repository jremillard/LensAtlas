# Folded camera lens with a bendable mirror, 4.9 mm, F/2.78, near focus

- lens: US6618209B2/example-q-near
- source: US6618209B2
- example: Example Q, near focus, in text.md
- type: camera lens, folded
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- f_number: 2.78
- half_field_deg: 29.9
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". Two flat mirrors and a
bendable one between them shift the light sideways. The bendable mirror is the stop. It is flat
for far objects and bends for near ones. This is the state "near focus" of Example Q. The other
states have folders of their own, because the shape of the mirrors is different.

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
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter 1.763.
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.05), (0, -19.05), (24.72, 0), (24.72,
  19.05), (24.72, -19.05).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 36.5899 | 1 | 1.48749 / 70.23 | surface 1 in the patent |
| 2 | sphere | 12.1684 | 2.7677 | air | surface 2 in the patent |
| 3 | sphere | -341.4943 | 1 | 1.48749 / 70.23 | surface 3 in the patent |
| 4 | sphere | 18.2089 | 11 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -5.3891 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 9.334195 | mirror | stop, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -6 | mirror | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -41.9025 | -2.6878 | 1.72916 / 54.68 | surface 8 in the patent |
| 13 | even asphere | 24.4119 | -1.0662 | air | surface 9 in the patent |
| 14 | sphere | -10.1322 | -8.067 | 1.61272 / 58.72 | surface 10 in the patent |
| 15 | sphere | 11.8044 | -0.8 | 1.80518 / 25.42 | surface 11 in the patent |
| 16 | sphere | -8.4876 | -3.5437 | air | surface 12 in the patent |
| 17 | sphere | 41.3432 | -2.2642 | 1.6516 / 58.55 | surface 13 in the patent |
| 18 | even asphere | 7.7623 | -0.1 | air | surface 14 in the patent |
| 19 | sphere | infinity | -1.5 | 1.51633 / 64.14 | surface 15 in the patent |
| 20 | sphere | infinity | -2 | 1.54771 / 62.84 | surface 16 in the patent |
| 21 | sphere | infinity | -1 | air | surface 17 in the patent |
| 22 | sphere | infinity | -1.4 | 1.51633 / 64.14 | surface 18 in the patent |
| 23 | sphere | infinity | -1.1889 | air | surface 19 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.204400E-05 | -5.682200E-09 | 2.919100E-09 | 0 |
| 18 | 0 | -8.755800E-04 | 3.446400E-05 | -2.063700E-06 | 4.686400E-08 |

| term | surface 8 |
|---|---|
| K | 0 |
| x^2 y^0 | 4.758700E-04 |
| x^0 y^2 | 3.562800E-04 |
| x^2 y^1 | 1.301300E-05 |
| x^4 y^0 | -3.363100E-06 |
| x^2 y^2 | -8.767100E-06 |
| x^2 y^3 | -1.486500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 60 | 0 | 0 | decenter first |
| 7 | 0 | 9.334195 | 30 | 0 | 0 | decenter first |
| 9 | 0 | 5.3891 | 30 | 0 | 0 | decenter first |
| 11 | 0 | 10.3923048 | 60 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- The patent prints 5.3891 for the distances from the first flat mirror to the bendable mirror and
  from there to the second flat mirror. The light runs along a line at 60 degrees there, and
  5.3891 mm is only the part along the old axis. The way of the light is 5.3891 / cos 60° =
  10.7782 mm. The text confirms it: it puts the bendable mirror 9.333 mm beside the axis, which is
  10.7782 sin 60°. With 10.7782 the rays meet within 0.005 mm on the axis, with 5.3891 the image
  is out of focus.
- The three tilts stand one line too high in the table. They belong to the three mirrors.
- The patent prints a focal length of 4.49 mm for this Example Q and 4.90 mm for Example P. The
  tables give 4.90 mm for Q and 4.49 mm for P, so the two are probably exchanged.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.005 to
  0.204 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
