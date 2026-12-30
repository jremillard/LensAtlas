# Eyepiece for a head-worn display with a freeform prism, 21.2 mm

- lens: US6097354A/example-1
- source: US6097354A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 21.2
- half_field_deg: 23.3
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.48), (0, -14.48), (19, 0), (19, 14.48),
  (19, -14.48).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 28.3437369 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -32.7773809 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 4.2238867 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.013403 | 0.022493 | 0.013403 |
| x^0 y^2 | 0.012405 | -0.058618 | 0.012405 |
| x^2 y^1 | 6.586300E-04 | 0.0022275 | 6.586300E-04 |
| x^0 y^3 | 4.163000E-04 | -0.0029641 | 4.163000E-04 |
| x^4 y^0 | 1.060400E-05 | 5.551800E-06 | 1.060400E-05 |
| x^2 y^2 | -8.379600E-06 | 4.800900E-05 | -8.379600E-06 |
| x^0 y^4 | -3.126700E-05 | -7.850000E-05 | -3.126700E-05 |
| x^4 y^1 | -4.946600E-07 | -2.569900E-07 | -4.946600E-07 |
| x^2 y^3 | 1.204000E-06 | 1.795100E-07 | 1.204000E-06 |
| x^0 y^5 | 1.009900E-06 | -7.799100E-07 | 1.009900E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.626 | -0.51 | 0 | 0 | decenter first |
| 4 | 0 | 32.1999863 | -8.47 | 0 | 0 | decenter first |
| 6 | 0 | -27.6739921 | 8.47 | 0 | 0 | decenter first |
| 8 | 0 | 25.9204298 | 45.51 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.025 to
  0.128 mm (rms diameter).
- Focal length: the patent prints none for this example. 21.2 mm was traced with a ray close to
  the axial ray (in y it is 20.15 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
