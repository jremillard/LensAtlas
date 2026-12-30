# Zoom lens with freeform prism, middle setting, 12.94 mm, F/11.25

- lens: US6603608B2/example-4-standard
- source: US6603608B2
- example: Example 4, middle setting, in text.md
- type: camera lens, folded, zoom
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 12.94
- f_number: 11.25
- half_field_deg: 21.2
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small electronic camera without any lens part that moves along the axis: the
stop moves sideways in front of the lens, so the light uses other parts of the free curved faces
and the focal length changes. One plastic prism with free curved faces. This is the middle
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
- Stop: surface 1.
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.1), (0, -13.1), (17.18, 0), (17.18, 13.1),
  (17.18, -13.1).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.8012307 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.602609 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.1839889 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.9942778 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.074251 | -0.024156 | -0.0085758 | -0.069884 |
| x^0 y^2 | -0.0077279 | -0.0095065 | -1.447400E-04 | -0.055435 |
| x^2 y^1 | 0.0036916 | 2.882500E-04 | -7.267500E-04 | -0.0033869 |
| x^0 y^3 | 0.0014047 | 2.035300E-04 | 3.437900E-04 | 4.908300E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.33 | -43.03 | 0 | 0 | decenter first |
| 4 | 0 | -4.9229384 | 62.21 | 0 | 0 | decenter first |
| 6 | 0 | 8.5014849 | -19.44 | 0 | 0 | decenter first |
| 8 | 0 | 9.6774998 | -44.77 | 0 | 0 | decenter first |
| 10 | 0 | 0.4515042 | -12.94 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (17.18, 0) | 4 | mm | 0.4 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±13.1), mean of the two | 3 | mm | 0.3 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 13.7931 | mm | 0.41 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.037 to
  0.404 mm (rms diameter).
- The table prints an index behind the last face of the prism, 1.4924. The light is in air there,
  and only so the printed focal lengths and the picture height come out.
- Focal lengths: the text prints 13.7931 and 14.3472 mm as Fx and Fy for this setting, and 14.34
  (x) and 13.88 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
