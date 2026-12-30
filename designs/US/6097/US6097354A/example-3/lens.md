# Eyepiece for a head-worn display with a freeform prism, 24.22 mm

- lens: US6097354A/example-3
- source: US6097354A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 24.22
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with only two free curved faces: the
light goes in through the front face, is reflected by the rear face, and leaves through the front
face again. The table runs backwards, from the eye to the display. By Olympus, from the patent
"Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.27), (0, -15.27), (20, 0), (20, 15.27),
  (20, -15.27).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16.34 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 21.6090639 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -54.8734243 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 2.6556368 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.01157 | 0.021743 | 0.01157 |
| x^0 y^2 | 0.010024 | -0.036639 | 0.010024 |
| x^2 y^1 | 0.0013882 | 6.653300E-04 | 0.0013882 |
| x^0 y^3 | 5.114800E-04 | 4.340100E-04 | 5.114800E-04 |
| x^4 y^0 | -1.569200E-05 | 2.294500E-05 | -1.569200E-05 |
| x^2 y^2 | -8.429900E-05 | -9.546900E-06 | -8.429900E-05 |
| x^0 y^4 | -2.998200E-05 | 3.423200E-05 | -2.998200E-05 |
| x^4 y^1 | 8.867200E-07 | 4.772800E-07 | 8.867200E-07 |
| x^2 y^3 | 1.944300E-06 | -7.747000E-08 | 1.944300E-06 |
| x^0 y^5 | 5.967100E-07 | 4.679400E-07 | 5.967100E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.982 | 25.03 | 0 | 0 | decenter first |
| 4 | 0 | 56.6100973 | -44.01 | 0 | 0 | decenter first |
| 6 | 0 | -25.7014022 | 44.01 | 0 | 0 | decenter first |
| 8 | 0 | 28.0972998 | 36.19 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.035 to
  0.094 mm (rms diameter).
- Focal length: the patent prints none for this example. 24.22 mm was traced with a ray close to
  the axial ray (in y it is 22.09 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
