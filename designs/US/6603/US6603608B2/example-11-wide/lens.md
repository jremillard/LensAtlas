# Zoom lens with freeform prisms, wide-angle setting, 3.24 mm, F/2.8

- lens: US6603608B2/example-11-wide
- source: US6603608B2
- example: Example 11, wide-angle setting, in text.md
- type: camera lens, folded, zoom
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.8
- half_field_deg: 28.8
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small electronic camera without any lens part that moves along the axis: the
stop stays in place inside the second prism and a small mirror near the picture in between turns a
little, so the light uses other parts of the free curved faces and the focal length changes. Two
plastic prisms with free curved faces and a small mirror between them. This is the wide-angle
setting. By Olympus, from the patent "Variable focal length optical element and optical system
using the same".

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
- Stop: surface 16.
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.31), (0, -18.31), (23.68, 0), (23.68,
  18.31), (23.68, -18.31).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | infinity | 5.8516159 | 1.4924 / 57.6 | surface 1 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -12.602609 | mirror | mirror inside the prism, surface 2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 8.2806937 | mirror | mirror inside the prism, surface 3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 5.3605416 | air | surface 4 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -5.285581 | mirror | surface 5 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -13.5744276 | 1.4924 / 57.6 | surface 6 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 9.1249802 | mirror | mirror inside the prism, surface 7 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 8.4069936 | mirror | stop, mirror inside the prism, surface 8 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 1.7774483 | air | surface 9 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.039466 | -0.024607 | -0.0053043 | -0.049315 | -0.033525 | 0.003348 | 0.017254 | -0.12819 |
| x^0 y^2 | -0.0076935 | -0.0046921 | 0.0027581 | -0.04352 | -0.024961 | -0.0047598 | 0.018557 | -0.059397 |
| x^2 y^1 | 6.242100E-04 | -2.692600E-04 | 1.022600E-04 | 0.0020999 | -4.964300E-04 | 3.425400E-04 | -9.113600E-04 | 0.030845 |
| x^0 y^3 | 3.498100E-04 | 6.936300E-05 | 9.327800E-05 | 0.0025138 | -6.187200E-05 | 8.459000E-04 | -5.275000E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -42.44 | 0 | 0 | decenter first |
| 3 | 0 | -4.8629406 | 61.62 | 0 | 0 | decenter first |
| 5 | 0 | 8.5014849 | -19.44 | 0 | 0 | decenter first |
| 7 | 0 | 11.1525384 | -67.55 | 0 | 0 | decenter first |
| 9 | 0 | -2.1010458 | 74.47 | 0 | 0 | decenter first |
| 11 | 0 | 4.3966616 | 90.68 | 0 | 0 | decenter first |
| 13 | 0 | -8.2720139 | -15.65 | 0 | 0 | decenter first |
| 15 | 0 | -2.5657624 | -127.34 | 0 | 0 | decenter first |
| 17 | 0 | -6.3253901 | 20.3 | 0 | 0 | decenter first |
| 19 | 0 | -0.919553 | -154.65 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (23.68, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±18.31), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.022 mm (rms diameter).
- Focal lengths: the text prints 3.9878 and 4.5045 mm as Fx and Fy for this setting. The focal
  length at the top comes from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The stop is the mirror face 8 in the patent, inside the second prism. Surface 1 here is
  only the tilt of the first face by 42.44 degrees (displacement 1 in the patent). The entrance
  pupil diameter is given for the light in front of the lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
