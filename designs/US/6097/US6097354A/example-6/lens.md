# Eyepiece for a head-worn display with a freeform prism, 19.9 mm

- lens: US6097354A/example-6
- source: US6097354A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 19.9
- half_field_deg: 18.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.36), (0, -11.36), (15, 0), (15, 11.36),
  (15, -11.36).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.645 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 13.0864522 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -36.3084033 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -3.5885788 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.010198 | 0.0091936 | 0.010198 |
| x^0 y^2 | 0.0077189 | -0.090127 | 0.0077189 |
| x^2 y^1 | 0.001151 | 0.0012366 | 0.001151 |
| x^0 y^3 | 5.768300E-04 | -0.0024718 | 5.768300E-04 |
| x^4 y^0 | -1.534000E-05 | 7.434700E-06 | -1.534000E-05 |
| x^2 y^2 | -4.152400E-05 | 2.875400E-05 | -4.152400E-05 |
| x^0 y^4 | -2.229400E-05 | -1.928600E-05 | -2.229400E-05 |
| x^4 y^1 | 2.475700E-07 | 3.523900E-07 | 2.475700E-07 |
| x^2 y^3 | 7.546500E-07 | 8.205400E-07 | 7.546500E-07 |
| x^0 y^5 | 2.700400E-07 | 6.294800E-07 | 2.700400E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.209 | 23.81 | 0 | 0 | decenter first |
| 4 | 0 | 36.4012004 | -50.05 | 0 | 0 | decenter first |
| 6 | 0 | -13.3417566 | 50.05 | 0 | 0 | decenter first |
| 8 | 0 | 20.9339802 | 21.26 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.06 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.045 to
  0.101 mm (rms diameter).
- Focal length: the patent prints none for this example. 19.9 mm was traced with a ray close to
  the axial ray (in y it is 19.09 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
