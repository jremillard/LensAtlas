# Electronic viewfinder eyepiece with a freeform prism, 18.282 mm

- lens: US6633337B1/example-9
- source: US6633337B1
- example: Example 9, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 18.282
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An electronic viewfinder of a camera: an eyepiece in front of a small display. One plastic prism
with free curved faces folds the light and works as the magnifier. The table runs backwards, from
the eye to the display. By Olympus, from the patent "Electronic camera".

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

- Object at a distance of -2000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.284 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 6.6854363 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.6120055 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 345.8211991 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 32.5102427 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.005996 | -0.011744 | -0.005996 | -0.18773 |
| x^0 y^2 | 1.856600E-04 | -0.0078289 | 1.856600E-04 | -1.929200E-04 |
| x^2 y^1 | -1.209800E-04 | 1.234000E-05 | -1.209800E-04 | 4.753800E-04 |
| x^0 y^3 | -9.375500E-06 | -1.483900E-05 | -9.375500E-06 | 1.265700E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.23 | -8.28 | 0 | 0 | decenter first |
| 4 | 0 | -7.9455989 | 27.69 | 0 | 0 | decenter first |
| 6 | 0 | 3.9289884 | -27.69 | 0 | 0 | decenter first |
| 8 | 0 | -55.2569737 | -84.33 | 0 | 0 | decenter first |
| 10 | 0 | 340.6329299 | 40.47 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 18.282 | mm | 0.18 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 17.973 | mm | 0.29 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (17.5, 0) | 5.576 | mm | 0.28 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 13.3) | 4.182 | mm | 0.33 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 2 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.052 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The focal lengths traced with parallel light are up to 1.2 % longer than the printed ones. With
  light that runs together towards a point 2 m away, as in the table, they are closer.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
