# Eyepiece for a head-worn display with freeform prisms, 11 mm

- lens: US6310736B1/example-14
- source: US6310736B1
- example: Example 14, in text.md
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

An eyepiece for a small display worn on the head. Two plastic prisms with free curved faces: the
one next to the display makes a picture between them, the other one is the magnifier. The table
runs backwards, from the eye to the display. The same prisms can also work as a camera lens. By
Olympus, from the patent "Image-forming optical system and viewing optical system".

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

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.56), (0, -11.56), (15, 0), (15, 11.56),
  (15, -11.56).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.05 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.3056631 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.1255244 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.1824921 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 4.47 | air | surface 6 in the patent |
| 12 | sphere | infinity | 0 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 6.1167271 | 1.4924 / 57.6 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -7.8325314 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 6.5411833 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | air | surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 1.89 | air | surface 12 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.019161 | -0.019087 | -0.019161 | -0.011135 | 0.10545 | -0.0051182 | 0.032033 | -0.094509 |
| x^0 y^2 | -0.0058442 | -0.013669 | -0.0058442 | -0.011057 | 0.081797 | -0.0081314 | 0.025913 | -0.0052203 |
| x^2 y^1 | -4.943200E-04 | 5.740400E-05 | -4.943200E-04 |  |  | 0.0024366 | -2.326600E-04 |  |
| x^0 y^3 | -1.110300E-04 | 6.435300E-05 | -1.110300E-04 |  |  | 0.0011208 | -1.853800E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.08 | -1.62 | 0 | 0 | decenter first |
| 4 | 0 | -7.302913 | 28.18 | 0 | 0 | decenter first |
| 6 | 0 | 3.9317239 | -28.18 | 0 | 0 | decenter first |
| 8 | 0 | 9.8909002 | -78.81 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 38.7 | 0 | 0 | decenter first |
| 13 | 0 | 0 | 11.87 | 0 | 0 | decenter first |
| 15 | 0 | 0.8462563 | -41.53 | 0 | 0 | decenter first |
| 17 | 0 | -5.206184 | -13.83 | 0 | 0 | decenter first |
| 19 | 0 | -2.3457452 | 35.21 | 0 | 0 | decenter first |
| 21 | 0 | 0 | -23.42 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.022 | printed | place of the image in the table |
| height_x | image height in x | (15, 0) | 2.945 | mm | 0.15 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 11.56) | 2.21 | mm | 0.18 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in a figure.
- The text gives a focal length of 11 mm for all examples alike. Traced with rays close to the
  axial ray it lies between 9.9 and 13.1 mm, so it is a round figure.
- The patent also gives values of its conditions (powers of parts of the system).

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.010 to
  0.073 mm (rms diameter).
- Focal length: 11 mm is the round figure that the text gives for all examples.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
