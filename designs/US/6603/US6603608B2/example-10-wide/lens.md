# Zoom lens with freeform prisms, wide-angle setting, 3.24 mm, F/2.8

- lens: US6603608B2/example-10-wide
- source: US6603608B2
- example: Example 10, wide-angle setting, in text.md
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
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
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
| 10 | sphere | infinity | -5.0269199 | mirror | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -7.0710678 | 1.4924 / 57.6 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 10 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -10 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 5 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 5.006316 | air | surface 11 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.15621 | -0.017425 | 0.012035 | -0.0055081 | -0.10186 | -0.034866 | -0.024856 | 0.0088801 | -0.013729 |
| x^1 y^1 | -0.063242 | -0.0085226 | -0.01167 | -0.064947 | 0.026699 | 0.0025768 | -0.0030864 | -0.00359 | 0.0029222 |
| x^0 y^2 | -0.11324 | -0.012542 | 0.0074465 | 0.02444 | -0.049334 | 0.0024323 | -0.0013922 | 0.012405 | -0.044155 |
| x^3 y^0 | -0.030843 | -7.066800E-04 | -5.378300E-04 | -0.0020766 | -0.0048336 | -0.0031876 | 1.685800E-04 | 7.134800E-04 | -0.0026051 |
| x^2 y^1 |  | -2.798600E-04 | -5.996800E-04 | 0.0027276 | -0.0058462 | -0.0032536 | -8.147400E-04 | 4.510300E-04 | 0.007608 |
| x^1 y^2 | -0.039515 | -7.397000E-04 | -2.817200E-04 | -0.0035336 | -0.006252 | -4.837600E-04 | 7.685200E-04 | 8.694000E-04 | -0.0024828 |
| x^0 y^3 | 0.0071802 | 8.442900E-05 | 1.221400E-04 | 3.731800E-04 | 0.0040751 | 4.522300E-04 | -1.027400E-04 | 1.619000E-04 | -0.0025736 |
| x^4 y^0 | -0.0020056 | 2.453900E-05 | 1.875800E-06 | 2.856100E-05 | 1.412400E-04 | -1.278100E-04 | 1.023000E-06 | -8.977500E-05 |  |
| x^3 y^1 | -0.020358 | 7.981400E-05 | -1.741900E-05 | 3.318100E-05 | 0.0016837 | 1.779400E-04 | 1.642200E-05 | 1.183400E-04 |  |
| x^2 y^2 | -0.01746 | -3.649300E-05 | -2.485900E-05 | -1.315400E-04 | 6.783900E-04 | 1.660400E-04 | 7.975500E-05 | -3.940000E-05 |  |
| x^1 y^3 | -0.01117 | 4.427300E-05 | -5.849300E-07 | -2.868600E-04 | -0.0012964 | -1.136800E-04 | -1.618100E-05 | -3.496500E-05 |  |
| x^0 y^4 | -0.009743 | -7.038500E-05 | 7.279900E-06 | 4.760100E-05 | -9.194700E-05 | -5.551700E-05 | -1.835900E-05 | -2.719600E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 5 | 0 | 5.411961 | -22.5 | 0 | 0 | decenter first |
| 7 | 0 | 5 | -45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 45.47 | -4.26 | 0 | decenter first |
| 11 | -0.3744469 | 4.958817 | 44.6092479 | 3.0355057 | -2.9902632 | decenter first |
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
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 4.2171 | mm | 0.13 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.044 to
  0.200 mm (rms diameter).
- Focal lengths: the text prints 4.2171 and 3.9066 mm as Fx and Fy for this setting, and 3.928 (x)
  and 4.276 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
