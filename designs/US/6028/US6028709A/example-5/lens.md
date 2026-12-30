# Eyepiece for a head-worn display with a freeform prism, 36.0 mm, 40 x 30.57 degrees

- lens: US6028709A/example-5
- source: US6028709A
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 36.02
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism with free curved faces, and a small display. The light is thrown to and fro inside
the prism, so the display can sit close to the head. The faces are shaped so that straight lines
stay straight in the picture. By Olympus, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z from surface 1 and tilt. Where it
  gives no Z, the distance behind the surface before counts along the axis of the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.285), (0, -15.285), (20, 0), (20, 15.285),
  (20, -15.285).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.598 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 13.9524817 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -5.6859338 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.1441523 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 11.4949078 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -7.325400E-04 | -0.0054596 | -7.325400E-04 | -0.0079978 |
| x^0 y^2 | -8.031200E-04 | -0.0056208 | -8.031200E-04 | -0.016793 |
| x^2 y^1 | -1.017100E-04 | 9.870600E-06 | -1.017100E-04 | 1.926700E-04 |
| x^0 y^3 | -2.118600E-05 | 1.780900E-05 | -2.118600E-05 | -6.950500E-05 |
| x^4 y^0 | -1.093100E-06 | -8.947100E-07 | -1.093100E-06 | 1.467100E-05 |
| x^2 y^2 | 2.362100E-06 | -5.284100E-07 | 2.362100E-06 | 3.574900E-05 |
| x^0 y^4 | -3.865200E-08 | -1.333600E-07 | -3.865200E-08 | 1.691500E-05 |
| x^4 y^1 | -4.114400E-09 | 9.069600E-09 | -4.114400E-09 | -4.225300E-07 |
| x^2 y^3 | -1.511900E-08 | -1.824100E-08 | -1.511900E-08 | -5.455700E-07 |
| x^0 y^5 | 1.064300E-09 | -7.062700E-09 | 1.064300E-09 | -1.847900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -22.942 | -4.12 | 0 | 0 | decenter first |
| 4 | 0 | 22.7212926 | 19.24 | 0 | 0 | decenter first |
| 6 | 0 | -26.0499335 | -19.24 | 0 | 0 | decenter first |
| 8 | 0 | 47.5617892 | -57.25 | 0 | 0 | decenter first |
| 10 | 0 | -1.584991 | 15.55 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.021 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.078 to
  0.134 mm (rms diameter).
- Focal length: the patent prints none for this example. 36.02 mm was traced with a ray close to
  the axial ray (in y it is 36.45 mm).
- A face that is used more than once has a row for each pass.
- Sharpness: the lens is probably made for a picture 1 m in front of the eye. With it the spots
  measure 0.028 mm on average, with an object at infinity 0.104 mm. The patent does not print an
  object distance.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
