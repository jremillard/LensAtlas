# Eyepiece for a head-worn display with a freeform prism, 22.34 mm

- lens: US6124977A/example-2
- source: US6124977A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 22.34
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
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.95 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 8.6612922 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.0949506 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.4650908 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 4.4188482 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0041581 | -0.01013 | -0.0041581 | 0.0032305 |
| x^0 y^2 | -0.0044223 | -0.0092658 | -0.0044223 | -0.029258 |
| x^2 y^1 | 2.881200E-05 | 2.103400E-05 | 2.881200E-05 | 7.428000E-04 |
| x^0 y^3 | -2.968000E-04 | -7.560600E-05 | -2.968000E-04 | -0.002232 |
| x^4 y^0 | 6.272200E-07 | -1.284200E-06 | 6.272200E-07 | -6.517800E-06 |
| x^2 y^2 | 4.491400E-06 | -2.779300E-06 | 4.491400E-06 | 2.744500E-04 |
| x^0 y^4 | -7.348100E-06 | 2.139300E-06 | -7.348100E-06 | 1.781200E-04 |
| x^4 y^1 | 9.249400E-09 | -5.457800E-09 | 9.249400E-09 | 2.158400E-06 |
| x^2 y^3 | 1.290700E-07 | -2.833800E-08 | 1.290700E-07 | -2.377000E-05 |
| x^0 y^5 | -8.189700E-08 | -6.412300E-09 | -8.189700E-08 | -7.757900E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.04 | -17.58 | 0 | 0 | decenter first |
| 4 | 0 | -9.2479466 | 29.54 | 0 | 0 | decenter first |
| 6 | 0 | 3.7755357 | -29.54 | 0 | 0 | decenter first |
| 8 | 0 | 7.9673722 | -53.19 | 0 | 0 | decenter first |
| 10 | 0 | -0.7356497 | 10.46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.042 to
  0.092 mm (rms diameter).
- Focal length: the patent prints none for this example. 22.34 mm was traced with a ray close to
  the axial ray (in y it is 21.54 mm).
- A face that is used more than once has a row for each pass.
- Aperture: the text prints no pupil size. The rays for the check were traced with 4 mm.
- Field: the text prints no angles. The rays for the check went to 10 degrees in x and 7.5 degrees
  in y.
- Sharpness: the lens is probably made for a picture 1 m in front of the eye. With it the spots
  measure 0.023 mm on average, with an object at infinity 0.065 mm. The patent does not print an
  object distance.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
