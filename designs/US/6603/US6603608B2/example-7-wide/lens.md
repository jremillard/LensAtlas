# Zoom lens with freeform prisms, wide-angle setting, 3.24 mm, F/2.8

- lens: US6603608B2/example-7-wide
- source: US6603608B2
- example: Example 7, wide-angle setting, in text.md
- type: camera lens, folded, zoom
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small electronic camera without any lens part that moves along the axis: a small
mirror near the picture in between turns a little, so the light uses other parts of the free
curved faces and the focal length changes. Two plastic prisms with free curved faces and a small
mirror between them. This is the wide-angle setting. By Olympus, from the patent "Variable focal
length optical element and optical system using the same".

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
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.34), (0, -20.34), (26.31, 0), (26.31,
  20.34), (26.31, -20.34).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 10 | 1.4924 / 57.6 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -13.0656296 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 5 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 7.0710678 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -5.63977 | mirror | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -7.0710678 | 1.4924 / 57.6 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 10 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -10 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 5 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 2.9981328 | air | surface 11 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.075849 | -0.026586 | -0.051519 | -0.12871 | -0.031069 | -0.0024548 | -0.01576 | 0.0084121 | -0.096675 |
| x^0 y^2 | -0.21001 | -0.014637 | 0.0098744 | 0.016332 | 0.0090969 | 0.0057651 | -0.0078317 | 0.0099052 | 0.10243 |
| x^2 y^1 | 0.018595 | 2.815300E-04 | 5.821300E-04 | -0.016372 | 0.0062273 | 0.0011599 | 3.121100E-05 | -7.843400E-04 | -0.031351 |
| x^0 y^3 |  | -1.450700E-05 | 2.508100E-04 | 0.004159 | -0.005256 | -3.471600E-04 | -1.308400E-04 | 1.353800E-04 | -0.0102 |
| x^4 y^0 | -0.0032713 | 5.253900E-05 | 2.413800E-04 | -4.002000E-04 | -2.400400E-04 | -1.291000E-04 | -2.996600E-05 | -4.156400E-04 | -0.0050995 |
| x^2 y^2 | 0.0018979 | -1.319700E-05 | 2.791700E-05 | -6.531800E-04 | -1.376500E-04 | 1.671200E-05 | 1.306700E-05 | -4.978100E-05 | -0.0098442 |
| x^0 y^4 | -0.0027954 | 4.764300E-06 | 3.155300E-06 | -3.147100E-04 | 2.797700E-05 | 5.541500E-06 | -1.168800E-06 | 1.394700E-06 | 5.046300E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 5 | 0 | 5.411961 | -22.5 | 0 | 0 | decenter first |
| 7 | 0 | 5 | -45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 52.9 | 0 | 0 | decenter first |
| 11 | 0 | 4.2653246 | 37.1 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 15 | 0 | 10 | 0 | 0 | 0 | decenter first |
| 17 | 0 | 10 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 5 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (26.31, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±20.34), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 3.2182 | mm | 0.097 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.022 to
  0.040 mm (rms diameter).
- The patent prints the coefficient x^0 y^2 of free-form surface FFS4 as -1.6332e-2. With it the
  picture is not sharp. With +1.6332e-2 it is sharp in all three settings, so the sign is a
  misprint, and the corrected number is used.
- Focal lengths: the text prints 3.2182 and 4.4903 mm as Fx and Fy for this setting, and 4.85 (x)
  and 3.212 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
