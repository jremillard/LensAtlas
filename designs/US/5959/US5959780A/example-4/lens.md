# Eyepiece for a head-worn display with a freeform prism, 32.89 mm

- lens: US5959780A/example-4
- source: US5959780A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 32.89
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One prism with three curved faces folds the light and
works as the magnifier. The table runs backwards, from the eye to the display. By Olympus, from
the patent "Head-mounted display apparatus comprising a rotationally asymmetric surface".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y and Z from the middle of the pupil, and one
  angle. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C5 for y², C7 for x², C8 for y³ and so
  on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 39.619 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 6.6695891 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.0898008 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 21.0756088 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 9.8291485 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 9 | surface 11 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.0047935 | -0.0077622 | -0.0047935 |
| x^0 y^2 | -0.0046506 | 0.019719 | -0.0046506 |
| x^2 y^1 | 1.697400E-05 | -5.031700E-04 | 1.697400E-05 |
| x^0 y^3 | 2.666900E-06 | 2.373400E-05 | 2.666900E-06 |
| x^4 y^0 | -3.584000E-07 | 4.558100E-05 | -3.584000E-07 |
| x^2 y^2 | -4.649100E-07 | 6.359300E-05 | -4.649100E-07 |
| x^0 y^4 | 5.453400E-07 | -2.011000E-04 | 5.453400E-07 |
| x^4 y^1 | -7.690900E-09 | -3.096600E-06 | -7.690900E-09 |
| x^2 y^3 | 4.464500E-08 | -1.336800E-06 | 4.464500E-08 |
| x^0 y^5 | 1.880200E-08 | 1.612200E-05 | 1.880200E-08 |
| x^6 y^0 | 1.381300E-11 | -2.718100E-08 | 1.381300E-11 |
| x^4 y^2 | 1.170600E-09 | 5.968000E-09 | 1.170600E-09 |
| x^2 y^4 | -5.279900E-11 | -6.594900E-08 | -5.279900E-11 |
| x^0 y^6 | -1.599400E-09 | -5.228600E-07 | -1.599400E-09 |
| x^6 y^1 | 4.756800E-12 | 2.088600E-09 | 4.756800E-12 |
| x^4 y^3 | -5.536200E-11 | 2.211600E-09 | -5.536200E-11 |
| x^2 y^5 | -4.611600E-11 | 2.429900E-09 | -4.611600E-11 |
| x^0 y^7 | 2.914400E-11 | 6.275800E-09 | 2.914400E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -22.1 | 0 | 0 | decenter first |
| 4 | 0 | -11.4969585 | 35.33 | 0 | 0 | decenter first |
| 6 | 0 | 5.5226977 | -35.33 | 0 | 0 | decenter first |
| 8 | 0 | 19.316019 | -70.87 | 0 | 0 | decenter first |
| 10 | 0 | 2.7974792 | 42.63 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- The patent also gives values of its conditions.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.083 to
  0.178 mm (rms diameter).
- Focal length: the patent prints none for this example. 32.89 mm was traced with a ray close to
  the axial ray (in y it is 32.09 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
