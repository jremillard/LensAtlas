# Folded camera lens with freeform prisms, 4.62 mm, F/4

- lens: US6603608B2/example-8
- source: US6603608B2
- example: Example 8, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 4
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for a small electronic camera that focuses by turning a small mirror near the picture in
between. Two plastic prisms with free curved faces do the rest. By Olympus, from the patent
"Variable focal length optical element and optical system using the same".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.55), (0, -14.55), (19.09, 0), (19.09,
  14.55), (19.09, -14.55).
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
| 10 | sphere | infinity | -5 | mirror | surface 6 in the patent |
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
| x^2 y^0 | -0.092076 | -0.024338 | -0.018608 | -0.077128 | -0.044476 | -0.0059099 | -0.014984 | 0.0076388 | -0.090408 |
| x^0 y^2 | -0.23071 | -0.017238 | 0.0096349 | 0.02748 | -0.0013062 | 0.0039073 | -0.0069285 | 0.009917 | 0.1084 |
| x^2 y^1 | 0.036581 | 2.417000E-04 | 4.170400E-04 | -0.0055612 | 0.0047688 | 9.886400E-04 | -2.479000E-04 | -8.445200E-04 | -0.01316 |
| x^0 y^3 |  | -3.760800E-05 | 1.595900E-04 | 0.0045222 | -0.0027422 | -4.676100E-05 | -5.452800E-05 | 1.331500E-04 | -0.0024614 |
| x^4 y^0 | -0.0021248 | -5.576700E-05 | -9.674700E-05 | 3.522200E-05 | -2.292000E-04 | -1.177500E-04 | -4.898900E-05 | -1.460400E-04 | 0.0012426 |
| x^2 y^2 | -0.01149 | -4.076300E-05 | -2.159000E-05 | -2.558400E-04 | -5.740100E-04 | -3.658500E-05 | -3.804800E-05 | -1.858300E-05 | -3.362600E-05 |
| x^0 y^4 | -0.003881 | -3.356400E-06 | -7.426100E-06 | -4.072600E-04 | -5.552600E-04 | 3.889200E-06 | 4.449100E-06 | -1.533200E-06 | -0.0034031 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 5 | 0 | 5.411961 | -22.5 | 0 | 0 | decenter first |
| 7 | 0 | 5 | -45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 11 | 0 | 5 | 45 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 15 | 0 | 10 | 0 | 0 | 0 | decenter first |
| 17 | 0 | 10 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 5 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (19.09, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±14.55), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 4.7506 | mm | 0.14 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.068 mm (rms diameter).
- Focal lengths: the text prints 4.7506 and 4.9801 mm as Fx and Fy for this setting, and 4.981 (x)
  and 4.744 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- Focusing: the mirror (surface 6 in the patent) turns by -0.31° for an object 0.5 m away and by
  -1.40° for one 0.25 m away. The numbers here are for infinity. A flat surface printed twice at
  the end of the table is left out.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
