# Folded eyepiece with a freeform prism, 21.85 mm

- lens: US6337776B1/example-3
- source: US6337776B1
- example: Example 3, in text.md
- type: viewfinder eyepiece, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 21.85
- half_field_deg: 11.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece made of a single plastic prism, for looking at a small picture. The light is folded
four times inside it, and free curved faces form the picture. By Olympus, from the patent "Prism
optical system".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.55), (0, -9.55), (6.64, 0), (6.64, 9.55),
  (6.64, -9.55).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17.03 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 4.6135894 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -6.8358278 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.8583013 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -5.2425133 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 6.7373691 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 0.6696892 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.020971 | -0.016504 | -0.020971 | -0.015165 | -0.011562 | -0.015165 |
| x^0 y^2 | -0.0083173 | -0.012502 | -0.0083173 | -0.0084339 | -0.010027 | -0.0084339 |
| x^2 y^1 | -6.622700E-04 | -1.622600E-04 | -6.622700E-04 | -3.220400E-04 | -3.776900E-04 | -3.220400E-04 |
| x^0 y^3 | 2.539000E-06 | 1.643300E-05 | 2.539000E-06 | 2.740700E-05 | 2.072400E-04 | 2.740700E-05 |
| x^4 y^0 | -4.572100E-06 |  | -4.572100E-06 | -1.697300E-08 |  | -1.697300E-08 |
| x^2 y^2 | -9.128800E-06 |  | -9.128800E-06 | -5.132300E-06 |  | -5.132300E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.4 | -5.16 | 0 | 0 | decenter first |
| 4 | 0 | -5.8385951 | 28.41 | 0 | 0 | decenter first |
| 6 | 0 | 2.940384 | -28.41 | 0 | 0 | decenter first |
| 8 | 0 | 8.6783525 | -6.51 | 0 | 0 | decenter first |
| 10 | 0 | 5.2693505 | 20.16 | 0 | 0 | decenter first |
| 12 | 0 | -3.1397226 | -20.16 | 0 | 0 | decenter first |
| 14 | 0 | 5.7636808 | -4.55 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (6.64, 0) | 2.53 | mm | 0.127 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, ±9.55), mean of the two | 3.66 | mm | 0.183 | printed | text, description of the examples |
| focal_length_x | focal length in x, from a ray 0.01 mm beside the middle ray | middle of the stop | 21.8 | mm | 0.44 | printed | text, description of the examples |
| focal_length_y | focal length in y, from a ray 0.01 mm beside the middle ray | middle of the stop | 21.9 | mm | 0.44 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.028 to
  0.088 mm (rms diameter).
- A face that is used more than once has a row for each pass: the light enters through a face that
  then works as a mirror, and it leaves through another face that was a mirror before.
- The table runs backwards, from the eye to the picture. The light traced backwards leaves the eye
  parallel. The picture can be a small display or the picture of a lens in front.
- The focal length at the top is the mean (square root of the product) of the two printed ones,
  21.8 and 21.9 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
