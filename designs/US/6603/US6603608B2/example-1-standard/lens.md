# Zoom lens with freeform lenses, middle setting, 9.52 mm, F/8.27

- lens: US6603608B2/example-1-standard
- source: US6603608B2
- example: Example 1, middle setting, in text.md
- type: camera lens, folded, zoom
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 9.52
- f_number: 8.27
- half_field_deg: 11.9
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small electronic camera without any lens part that moves along the axis: the
stop moves sideways in front of the lens, so the light uses other parts of the free curved faces
and the focal length changes. Three lens parts with free curved faces. This is the middle setting.
By Olympus, from the patent "Variable focal length optical element and optical system using the
same".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.28), (0, -7.28), (9.54, 0), (9.54, 7.28),
  (9.54, -7.28).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15.38 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 3.35 | 1.4924 / 57.6 | surface 2 in the patent |
| 3 | XY polynomial | infinity | 21.27 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 4.9536207 | 1.4924 / 57.6 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0.868456 | air | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.3252318 | 1.4924 / 57.6 | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 4.9686742 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.069763 | -0.0024705 | 0.10032 | 3.282800E-05 | 0.12842 | -0.019454 |
| x^0 y^2 | 0.070738 | -0.0030274 | 0.050814 | -0.037727 | 0.13127 | -0.012829 |
| x^2 y^1 | -0.0014579 | -3.351500E-05 | -0.0082932 | -0.0062406 | 0.0027866 | -1.922600E-05 |
| x^0 y^3 | -0.0013384 | -7.403700E-04 | 0.0031329 | -1.986300E-04 | 0.0011877 | 0.0033786 |
| x^4 y^0 | -4.812000E-05 | -6.179100E-05 |  |  | 0.0019463 | 0.0045133 |
| x^2 y^2 | 2.346900E-06 | 6.759700E-05 |  |  | 0.0031862 | 0.004613 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 7.81 | 0 | 0 | decenter first |
| 6 | 0 | 0.6794424 | 11.46 | 0 | 0 | decenter first |
| 8 | 0 | 0.3036186 | -13.88 | 0 | 0 | decenter first |
| 10 | 0 | 0.3137414 | -4.32 | 0 | 0 | decenter first |
| 12 | 0 | 0.6528986 | -1.07 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (9.54, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±7.28), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 9.3647 | mm | 0.28 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.019 to
  0.079 mm (rms diameter).
- The patent prints the coefficient x^2 y^0 of free-form surface FFS5 as 1.6842e-1. With it the
  picture is far from sharp. With 1.2842e-1 it is sharp in all three settings, and so this is
  used. A misread digit.
- Focal lengths: the text prints 10.0604 and 9.3647 mm as Fx and Fy for this setting, and 11.06
  (x) and 9.259 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
