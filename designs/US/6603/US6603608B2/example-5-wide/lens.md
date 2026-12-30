# Zoom lens with freeform prisms, wide-angle setting, 3.24 mm, F/2.8

- lens: US6603608B2/example-5-wide
- source: US6603608B2
- example: Example 5, wide-angle setting, in text.md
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
| 1 | sphere | infinity | 0.86 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 13.8049245 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.4979458 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 11.0714336 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.56 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -4.7844244 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 11.5511642 | 1.4924 / 57.6 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -18.938591 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 9.4226798 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 1.9973117 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.087293 | -0.017878 | 0.0050185 | 0.0044531 | 0.078401 | 0.0037871 | 0.026293 | 0.12716 |
| x^0 y^2 | -0.069361 | -0.010666 | 0.0066143 | 0.0077257 | 0.081878 | 0.0045698 | 0.024866 | 0.01549 |
| x^2 y^1 | 0.020873 | 6.303600E-04 | 7.441600E-06 | 0.0042976 | 0.0032392 | 0.0037727 | 7.998700E-04 | -0.022819 |
| x^0 y^3 | 0.0092479 | 7.474000E-04 | 8.760000E-04 | 0.0092529 | -0.0015361 | 0.0016021 | 3.156000E-04 |  |
| x^4 y^0 | -0.010181 | -4.730100E-05 | -1.256000E-04 | -7.749700E-04 | -2.287800E-04 | 4.513000E-05 | 1.789100E-05 | -0.0038749 |
| x^2 y^2 | -0.021485 | 2.169700E-05 | 1.765500E-05 | -4.596700E-04 | -6.782700E-04 | 4.620800E-04 | -1.350000E-06 | -0.0059841 |
| x^0 y^4 | -0.0027858 | 9.496100E-06 | -2.658500E-05 | -1.881900E-05 | 1.195200E-04 | 1.886000E-04 | 9.167100E-06 | -7.168600E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 7.07 | 0 | 0 | decenter first |
| 4 | 0 | 1.1377871 | -27.43 | 0 | 0 | decenter first |
| 6 | 0 | -3.5555474 | -46.17 | 0 | 0 | decenter first |
| 8 | 0 | 4.8071049 | -23.47 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -39.72 | 0 | 0 | decenter first |
| 12 | 0 | -2.7855489 | 165.8 | 0 | 0 | decenter first |
| 14 | 0 | 2.1809643 | 15.05 | 0 | 0 | decenter first |
| 16 | 0 | 9.1385486 | 9.13 | 0 | 0 | decenter first |
| 18 | 0 | 2.8052281 | -19 | 0 | 0 | decenter first |
| 20 | 0 | -0.1234745 | 3.58 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (26.31, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±20.34), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 3.1665 | mm | 0.095 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.044 mm (rms diameter).
- Focal lengths: the text prints 3.1665 and 3.0303 mm as Fx and Fy for this setting, and 3.373 (x)
  and 3.167 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
