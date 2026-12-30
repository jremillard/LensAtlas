# Zoom lens with freeform prism, wide-angle setting, 6.84 mm, F/5.95

- lens: US6603608B2/example-3-wide
- source: US6603608B2
- example: Example 3, wide-angle setting, in text.md
- type: camera lens, folded, zoom
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: 5.95
- half_field_deg: 16.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small electronic camera without any lens part that moves along the axis: a small
mirror near the picture in between turns a little, so the light uses other parts of the free
curved faces and the focal length changes. A plastic lens and a prism, both with free curved
faces, and a small mirror between them. This is the wide-angle setting. By Olympus, from the
patent "Variable focal length optical element and optical system using the same".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.17), (0, -10.17), (13.15, 0), (13.15,
  10.17), (13.15, -10.17).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 18.19 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 5.81 | 1.4924 / 57.6 | surface 2 in the patent |
| 3 | XY polynomial | infinity | 6 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -2.8750263 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 15 | 1.4924 / 57.6 | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -13.0656296 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 18.4775907 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 2 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 3 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.084415 | -0.044064 | -0.1333 | -0.016578 | 0.0089048 | 0.16011 |
| x^0 y^2 | 0.096518 | -0.021382 | -0.073889 | -0.013634 | 0.0074252 | 0.057598 |
| x^2 y^1 | -0.0058465 | -0.0022798 | -0.0012524 | 4.411900E-04 | 3.862500E-04 | -0.10739 |
| x^0 y^3 | -1.544800E-04 | 0.0018454 | -0.0096175 | 1.247900E-04 | -1.057700E-05 | -0.024942 |
| x^4 y^0 | -2.150200E-04 | -1.521600E-04 | 0.0014225 | 1.368900E-06 | -1.270100E-06 | 0.023486 |
| x^2 y^2 | -1.482600E-05 | 4.983400E-04 | 0.0020965 | 1.254100E-05 | 1.713600E-06 | 0.0020045 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 35.1 | 0 | 0 | decenter first |
| 6 | 0 | 4.0907486 | -125.1 | 0 | 0 | decenter first |
| 8 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 10 | 0 | 5.411961 | 45 | 0 | 0 | decenter first |
| 12 | 0 | -7.6536686 | 22.5 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (13.15, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±10.17), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 6.5812 | mm | 0.2 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.020 to
  0.198 mm (rms diameter).
- Focal lengths: the text prints 6.3412 and 6.5812 mm as Fx and Fy for this setting, and 6.992 (x)
  and 6.609 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
