# Zoom lens with freeform lenses, telephoto setting, 13.14 mm, F/11.43

- lens: US6603608B2/example-2-telephoto
- source: US6603608B2
- example: Example 2, telephoto setting, in text.md
- type: camera lens, folded, zoom
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 13.14
- f_number: 11.43
- half_field_deg: 8.7
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small electronic camera without any lens part that moves along the axis: a small
mirror near the picture in between turns a little, so the light uses other parts of the free
curved faces and the focal length changes. Two groups of plastic lenses with free curved faces and
a small mirror between them. This is the telephoto setting. By Olympus, from the patent "Variable
focal length optical element and optical system using the same".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.25), (0, -5.25), (6.94, 0), (6.94, 5.25),
  (6.94, -5.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15.15 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 5.55 | 1.4924 / 57.6 | surface 2 in the patent |
| 3 | XY polynomial | infinity | 9.3 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -7.5236372 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 4.6241209 | 1.4924 / 57.6 | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.5086 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 3.6019958 | 1.4924 / 57.6 | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.6775731 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 3 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.059209 | -0.031345 | 0.18127 | 0.14784 | 0.14831 | -0.030939 |
| x^0 y^2 | 0.053177 | -0.032863 | 0.10379 | -0.01447 | 0.069016 | -0.047516 |
| x^2 y^1 | -0.0064226 | 2.369600E-04 | -0.007534 | -6.529200E-04 | -0.015577 | -0.03085 |
| x^0 y^3 | -0.0058708 | -0.0049922 | -0.006557 | -0.0028406 | -0.0017133 | -0.0055518 |
| x^4 y^0 | -7.651900E-05 | 6.537700E-05 |  |  | 6.849100E-04 | 0.0020075 |
| x^2 y^2 | 7.024200E-04 | 9.980700E-04 |  |  | 0.001003 | 0.0053172 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 50.29 | 0 | 0 | decenter first |
| 6 | 0 | 6.2484625 | -127.07 | 0 | 0 | decenter first |
| 8 | 0 | 1.0862808 | -1.3 | 0 | 0 | decenter first |
| 10 | 0 | 1.1628525 | 26.54 | 0 | 0 | decenter first |
| 12 | 0 | 2.8610534 | -16.46 | 0 | 0 | decenter first |
| 14 | 0 | 0.0347825 | -22 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (6.94, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±5.25), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 14.7929 | mm | 0.44 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.027 to
  0.056 mm (rms diameter).
- Focal lengths: the text prints 14.7929 and 14.9346 mm as Fx and Fy for this setting, and 14.89
  (x) and 14.73 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
