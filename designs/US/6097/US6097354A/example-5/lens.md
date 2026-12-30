# Eyepiece for a head-worn display with a freeform prism, 22.13 mm

- lens: US6097354A/example-5
- source: US6097354A
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 22.13
- half_field_deg: 22.6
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 14), (0, -14), (18.5, 0), (18.5, 14), (18.5,
  -14).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.933 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -16.9812673 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -16.7534827 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.0757218 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.026371 | -0.001768 | -0.026371 |
| x^0 y^2 | -0.01086 | -0.0013991 | -0.01086 |
| x^2 y^1 | 8.415200E-04 | 5.514600E-04 | 8.415200E-04 |
| x^0 y^3 | 2.632800E-04 | 3.725300E-04 | 2.632800E-04 |
| x^4 y^0 | 1.908200E-05 | 5.720400E-06 | 1.908200E-05 |
| x^2 y^2 | -1.476100E-04 | 2.756200E-05 | -1.476100E-04 |
| x^0 y^4 | -8.865000E-05 | 2.093900E-05 | -8.865000E-05 |
| x^4 y^1 | -3.355400E-06 | -1.332000E-06 | -3.355400E-06 |
| x^2 y^3 | 3.589900E-07 | -6.674300E-07 | 3.589900E-07 |
| x^0 y^5 | 1.292200E-06 | 2.946600E-07 | 1.292200E-06 |
| x^6 y^0 | 4.958700E-09 | -1.006400E-08 | 4.958700E-09 |
| x^4 y^2 | 6.778900E-07 | -1.134100E-07 | 6.778900E-07 |
| x^2 y^4 | 8.236400E-07 | -1.269600E-07 | 8.236400E-07 |
| x^0 y^6 | 1.420100E-07 | -2.994700E-08 | 1.420100E-07 |
| x^6 y^1 | -5.910200E-09 | -1.665300E-09 | -5.910200E-09 |
| x^4 y^3 | -3.411100E-08 | -6.359200E-09 | -3.411100E-08 |
| x^2 y^5 | -2.759600E-08 | -5.995000E-09 | -2.759600E-08 |
| x^0 y^7 | -3.854600E-09 | -1.310900E-09 | -3.854600E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 14.447 | -133.66 | 0 | 0 | decenter first |
| 4 | 0 | -1.6760191 | 163.42 | 0 | 0 | decenter first |
| 6 | 0 | 3.2393357 | -163.42 | 0 | 0 | decenter first |
| 8 | 0 | -3.3568928 | -177.32 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the coefficient of x^2 y^5 of free-form surface 2 as -5.995e-08. With it the
  picture is not sharp. With -5.995e-09 it is, and so this is used.
- The patent prints the coefficient of x^6 y^0 of free-form surface 2 as 1.0064e-08. With it the
  picture is not sharp. With -1.0064e-08 it is, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.011 to
  0.078 mm (rms diameter).
- Focal length: the patent prints none for this example. 22.13 mm was traced with a ray close to
  the axial ray (in y it is 21.46 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
