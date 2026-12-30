# Electronic viewfinder eyepiece with a freeform prism, 18.929 mm

- lens: US6633337B1/example-8
- source: US6633337B1
- example: Example 8, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 18.929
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
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.124 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 10.59 | 1.4922 / 57.5 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.9748393 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 9.7742016 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 9.0550892 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.028411 | 0.0066975 | 0.011558 | 0.0066975 |
| x^0 y^2 | 0.022153 | 0.0020409 | 0.0099446 | 0.0020409 |
| x^2 y^1 |  | -7.915900E-05 | -1.137300E-04 | -7.915900E-05 |
| x^0 y^3 |  | -1.860500E-05 | -7.062700E-05 | -1.860500E-05 |
| x^2 y^2 | -3.131900E-05 | -7.545800E-06 | -4.640700E-06 | -7.545800E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -47.72 | 0 | 0 | decenter first |
| 5 | 0 | -7.6707853 | -28.24 | 0 | 0 | decenter first |
| 7 | 0 | 3.4575011 | 28.24 | 0 | 0 | decenter first |
| 9 | 0 | -4.6280677 | -4.59 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 18.929 | mm | 0.3 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 17.612 | mm | 0.31 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (17.5, 0) | 5.576 | mm | 0.28 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 13.3) | 4.182 | mm | 0.33 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 2 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.009 to
  0.087 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The focal lengths traced with parallel light are up to 1.2 % longer than the printed ones. With
  light that runs together towards a point 2 m away, as in the table, they are closer.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
