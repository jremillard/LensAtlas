# Eyepiece for a head-worn display with a freeform prism, 21.58 mm

- lens: US6124977A/example-1
- source: US6124977A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 21.58
- wavelength_um: 0.58756
- reading: AI

## Description

One prism of plastic with free curved faces in front of the eye, and a small display. The light is
reflected inside the prism, so the display can sit close to the head. The mirror coating is not
larger than needed, so that no stray light gets into the picture. By Olympus, from the patent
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4 mm for drawings.
- Field: not given.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.37 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 23.1377571 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -38.181935 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0.6265264 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.013993 | 0.02875 | 0.013993 |
| x^0 y^2 | 0.011128 | -0.10561 | 0.011128 |
| x^2 y^1 | 0.0012235 | 0.002671 | 0.0012235 |
| x^0 y^3 | 9.664500E-04 | -0.0030206 | 9.664500E-04 |
| x^4 y^0 | 1.034400E-05 | 2.737000E-05 | 1.034400E-05 |
| x^2 y^2 | -3.222000E-05 | 2.049100E-05 | -3.222000E-05 |
| x^0 y^4 | -6.824800E-05 | -1.705000E-05 | -6.824800E-05 |
| x^4 y^1 | -7.439800E-07 | 2.368900E-07 | -7.439800E-07 |
| x^2 y^3 | 1.388800E-06 | -9.262500E-07 | 1.388800E-06 |
| x^0 y^5 | 1.599800E-06 | 8.332400E-07 | 1.599800E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.53 | 7.36 | 0 | 0 | decenter first |
| 4 | 0 | 32.027905 | -39.25 | 0 | 0 | decenter first |
| 6 | 0 | -10.1627918 | 39.25 | 0 | 0 | decenter first |
| 8 | 0 | 23.2518357 | 37.64 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.041 to
  0.098 mm (rms diameter).
- Focal length: the patent prints none for this example. 21.58 mm was traced with a ray close to
  the axial ray (in y it is 22.64 mm).
- A face that is used more than once has a row for each pass.
- Aperture: the text prints no pupil size. The rays for the check were traced with 4 mm.
- Field: the text prints no angles. The rays for the check went to 10 degrees in x and 7.5 degrees
  in y.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
