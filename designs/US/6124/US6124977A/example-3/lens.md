# Eyepiece for a head-worn display with a freeform prism, 37.74 mm

- lens: US6124977A/example-3
- source: US6124977A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 37.74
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
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 38.43 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 9.2634804 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.3521359 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 13.1325851 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -7.9412494 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -2.993847 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0088876 | -0.0086703 | -0.0088876 | -0.0035118 | 0.01087 |
| x^0 y^2 | -3.691100E-04 | -0.0043372 | -3.691100E-04 | -3.491300E-04 | 0.0053077 |
| x^2 y^1 | -1.629200E-04 | -2.724500E-05 | -1.629200E-04 | -1.327900E-04 | -6.127200E-04 |
| x^0 y^3 | -6.833400E-05 | -5.974300E-05 | -6.833400E-05 | -9.103000E-05 | -5.450400E-04 |
| x^4 y^0 | 2.670900E-06 | -2.536400E-08 | 2.670900E-06 | 2.688200E-06 | -2.275200E-05 |
| x^2 y^2 | -3.363600E-06 | -1.004300E-06 | -3.363600E-06 | -1.885300E-06 | -5.497200E-05 |
| x^0 y^4 | -4.997700E-07 | 1.215900E-06 | -4.997700E-07 | -9.480200E-07 | 1.346300E-05 |
| x^4 y^1 | 1.132300E-07 | -9.297900E-09 | 1.132300E-07 | 3.883700E-07 | 5.386300E-06 |
| x^2 y^3 | -7.426400E-08 | -2.208000E-08 | -7.426400E-08 | -7.284700E-08 | -1.069300E-06 |
| x^0 y^5 | -4.074300E-10 | -3.385900E-08 | -4.074300E-10 | 3.993300E-08 | -3.200300E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.24 | 0.52 | 0 | 0 | decenter first |
| 4 | 0 | -9.1563056 | 26.17 | 0 | 0 | decenter first |
| 6 | 0 | 4.1321591 | -26.17 | 0 | 0 | decenter first |
| 8 | 0 | 20.7100388 | -5.4 | 0 | 0 | decenter first |
| 10 | 0 | 8.7874091 | 45.9 | 0 | 0 | decenter first |
| 12 | 0 | 0.1657711 | -2.44 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.041 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.210 to
  0.223 mm (rms diameter).
- Focal length: the patent prints none for this example. 37.74 mm was traced with a ray close to
  the axial ray (in y it is 39.15 mm).
- A face that is used more than once has a row for each pass.
- Sharpness: with an object at infinity all points of the picture are blurred by the same 0.2 mm
  or so. They are sharp if the picture is about 0.5 m from the eye. The patent does not print an
  object distance for this.
- Aperture: the text prints no pupil size. The rays for the check were traced with 4 mm.
- Field: the text prints no angles. The rays for the check went to 10 degrees in x and 7.5 degrees
  in y.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
