# Eyepiece for a head-worn display with a freeform prism, 28.26 mm

- lens: US5959780A/example-5
- source: US5959780A
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 28.26
- half_field_deg: 24.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.25), (0, -15.25), (20, 0), (20, 15.25),
  (20, -15.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 38.369 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -87.879 | 8.1021393 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.2206543 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -87.879 | 10.4069548 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.3150189 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 9 | surface 11 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.0091521 | -0.0018708 | -0.0091521 |
| x^0 y^2 | -0.009862 | -0.0034909 | -0.009862 |
| x^2 y^1 | 8.091700E-06 | 1.753800E-04 | 8.091700E-06 |
| x^0 y^3 | 6.223500E-05 | -7.319500E-05 | 6.223500E-05 |
| x^4 y^0 | -1.141300E-06 | 4.020300E-05 | -1.141300E-06 |
| x^2 y^2 | -1.596800E-06 | 1.114000E-04 | -1.596800E-06 |
| x^0 y^4 | 9.218200E-07 | -5.357800E-04 | 9.218200E-07 |
| x^4 y^1 | 1.199200E-08 | 8.612600E-06 | 1.199200E-08 |
| x^2 y^3 | 1.388300E-08 | -4.305400E-06 | 1.388300E-08 |
| x^0 y^5 | -9.823400E-08 | -3.345700E-06 | -9.823400E-08 |
| x^6 y^0 | -1.544300E-10 | -1.521100E-08 | -1.544300E-10 |
| x^4 y^2 | -2.357000E-09 | -2.720200E-07 | -2.357000E-09 |
| x^2 y^4 | -5.058000E-09 | -2.198300E-07 | -5.058000E-09 |
| x^0 y^6 | -1.037900E-08 | 6.380200E-06 | -1.037900E-08 |
| x^6 y^1 | 1.555300E-12 | -2.973700E-08 | 1.555300E-12 |
| x^4 y^3 | 5.907700E-11 | 3.033100E-08 | 5.907700E-11 |
| x^2 y^5 | 1.430600E-10 | 1.887000E-08 | 1.430600E-10 |
| x^0 y^7 | 4.606300E-10 | -2.803800E-07 | 4.606300E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -4.83 | 0 | 0 | decenter first |
| 4 | 0 | -4.4018281 | 28.62 | 0 | 0 | decenter first |
| 6 | 0 | -0.0169166 | -28.62 | 0 | 0 | decenter first |
| 8 | 0 | 18.2304767 | -42.11 | 0 | 0 | decenter first |
| 10 | 0 | 6.7104303 | -8.63 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- The patent also gives values of its conditions.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.090 to
  0.273 mm (rms diameter).
- Focal length: the patent prints none for this example. 28.26 mm was traced with a ray close to
  the axial ray (in y it is 25.54 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
