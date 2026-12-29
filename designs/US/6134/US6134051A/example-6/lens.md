# Eyepiece for a head-worn display with a freeform prism, 17.98 mm

- lens: US6134051A/example-6
- source: US6134051A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 17.98
- half_field_deg: 15.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a reflecting display worn on the head. One plastic prism with free curved faces
folds the light and works as the magnifier, and the lamp shines on the display through the same
prism. The lamp side of the patent is left out here. The table runs backwards, from the eye to the
display. By Olympus, from the patent "Optical system for image observation".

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
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -500 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.45), (0, -9.45), (12.5, 0), (12.5, 9.45),
  (12.5, -9.45).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.19 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 7.4001736 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.6525556 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.0405346 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.5208902 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.510200E-04 | -0.0083088 | -4.510200E-04 | -0.038343 |
| x^0 y^2 | 0.002957 | -0.0047191 | 0.002957 | -0.022415 |
| x^2 y^1 | -3.653600E-04 | -1.949300E-04 | -3.653600E-04 | -0.0010232 |
| x^0 y^3 | -1.184100E-04 | -2.017500E-04 | -1.184100E-04 | -0.0010407 |
| x^4 y^0 | 2.495200E-06 | 4.033000E-06 | 2.495200E-06 | 1.028300E-04 |
| x^2 y^2 | -6.477400E-06 | 1.347700E-05 | -6.477400E-06 | 8.796500E-05 |
| x^0 y^4 | 3.164700E-07 | 1.227700E-05 | 3.164700E-07 | 1.436300E-04 |
| x^4 y^1 | 1.773400E-07 | -2.455600E-08 | 1.773400E-07 |  |
| x^2 y^3 | -2.303000E-07 | -4.267600E-07 | -2.303000E-07 |  |
| x^0 y^5 | -2.035300E-08 | -3.948300E-07 | -2.035300E-08 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.58 | -12.66 | 0 | 0 | decenter first |
| 4 | 0 | -8.7137093 | 28.38 | 0 | 0 | decenter first |
| 6 | 0 | 4.149019 | -28.38 | 0 | 0 | decenter first |
| 8 | 0 | 9.467983 | -47.15 | 0 | 0 | decenter first |
| 10 | 0 | 0.2320171 | 18.41 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (12.5, 0) | 4.065 | mm | 0.2 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 9.45) | 3.05 | mm | 0.24 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.006 to
  0.025 mm (rms diameter).
- Focal length: the patent prints none for this example. 17.98 mm was traced with a ray close to
  the axial ray (in y it is 16.27 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The text prints full angles.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
