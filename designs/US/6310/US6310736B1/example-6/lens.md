# Eyepiece of a head-mounted display, two free-form prisms with an intermediate image, field 30 degrees, example 6

- lens: US6310736B1/example-6
- source: US6310736B1
- example: Example 6, in text.md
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
| 1 | sphere | infinity | 24.99 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 6.3294952 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.3010492 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.93358 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | light leaves the prism beside the eye, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 7 | air | reference plane, surface 6 in the patent |
| 12 | sphere | infinity | -1.52 | air | reference plane, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2.6646995 | 1.4924 / 57.6 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -4.3574107 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 4.6970275 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | air | light leaves the prism beside the display, surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 0.41 | air | surface 12 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.017887 | -0.018463 | -0.017887 | -0.011402 | -0.0017857 | -0.036345 | -0.0017857 | -0.12578 |
| x^0 y^2 | -0.0071191 | -0.014668 | -0.0071191 | -0.036961 | 0.0038405 | -0.027942 | 0.0038405 | -0.16091 |
| x^2 y^1 | -7.181100E-04 | -3.954100E-05 | -7.181100E-04 |  | -0.0019232 |  | -0.0019232 |  |
| x^0 y^3 | -8.738100E-05 | 3.579000E-06 | -8.738100E-05 |  | -4.223100E-05 |  | -4.223100E-05 |  |
| x^4 y^0 | -1.591500E-06 | -1.771000E-06 | -1.591500E-06 |  | -6.134800E-05 |  | -6.134800E-05 |  |
| x^2 y^2 | -1.394700E-05 | -3.237300E-06 | -1.394700E-05 |  | -1.360500E-04 |  | -1.360500E-04 |  |
| x^0 y^4 | 1.600100E-06 | -4.718000E-07 | 1.600100E-06 |  | -1.480100E-05 |  | -1.480100E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.4 | -25.04 | 0 | 0 | decenter first |
| 4 | 0 | -10.2194663 | 38.3 | 0 | 0 | decenter first |
| 6 | 0 | 4.0971072 | -38.3 | 0 | 0 | decenter first |
| 8 | 0 | 6.341092 | -56.28 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -2.88 | 0 | 0 | decenter first |
| 13 | 0 | 2.06 | -35.77 | 0 | 0 | decenter first |
| 15 | 0 | -3.6575233 | 38.27 | 0 | 0 | decenter first |
| 17 | 0 | 1.2210946 | -38.27 | 0 | 0 | decenter first |
| 19 | 0 | 6.4513512 | -55.93 | 0 | 0 | decenter first |
| 21 | 0 | 0 | 2.96 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.05 | printed | place of the display in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 4 mm. They meet within 0.088 to
  0.236 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.004 mm.
- The printed focal length of 11 mm stands for all 18 examples. Near the middle ray the table
  gives 10.23 mm across the fold (x) and 10.82 mm in the plane of the fold (y).
- Printed size of the display: 5.89 x 4.42 mm. The rays at the edge of the printed field meet it
  at x = -2.95 mm and at y = -2.19 and 2.29 mm, so the display is filled with some distortion.
- The patent prints the shifts of surfaces 2 to 6 from surface 1, and those of surfaces 8 to 12
  from surface 7, which stands on the middle ray behind surface 6.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
