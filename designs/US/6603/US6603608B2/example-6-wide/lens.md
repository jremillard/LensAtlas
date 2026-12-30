# Zoom lens with freeform prisms, wide-angle setting, 3.24 mm, F/2.8

- lens: US6603608B2/example-6-wide
- source: US6603608B2
- example: Example 6, wide-angle setting, in text.md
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
| 1 | sphere | infinity | 1.39 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.737598 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -4.0139225 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 5.2916553 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.5735775 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -5.8816638 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 13.8114155 | 1.4924 / 57.6 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -12.3793878 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 11.337958 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 1.9851232 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.020502 | -0.024681 | -0.020502 | -0.12402 | 0.088853 | 0.01081 | 0.02584 | -0.012053 |
| x^0 y^2 | 0.010674 | 0.0016989 | 0.010674 | -0.054383 | 0.03111 | -0.0020778 | 0.019622 | 0.0038084 |
| x^2 y^1 | 0.0018593 | 0.0050453 | 0.0018593 | 0.00158 | 0.0065297 | 8.940400E-04 | 4.707100E-04 | 0.001386 |
| x^0 y^3 | -1.112300E-04 | -3.962600E-04 | -1.112300E-04 | 0.0082192 | 0.0086293 | 4.780700E-04 | 3.646600E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.14 | -25.99 | 0 | 0 | decenter first |
| 4 | 0 | -3.1702613 | 32.58 | 0 | 0 | decenter first |
| 6 | 0 | 1.1972576 | -32.58 | 0 | 0 | decenter first |
| 8 | 0 | 6.1534124 | -52.97 | 0 | 0 | decenter first |
| 10 | 0 | -0.3521983 | -38.02 | 0 | 0 | decenter first |
| 12 | 0 | -3.1774253 | 128.63 | 0 | 0 | decenter first |
| 14 | 0 | -3.7482398 | 52.67 | 0 | 0 | decenter first |
| 16 | 0 | 9.4920893 | 17.24 | 0 | 0 | decenter first |
| 18 | 0 | 4.1912778 | -25.4 | 0 | 0 | decenter first |
| 20 | 0 | -0.2714517 | 7.71 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (26.31, 0) | 1.6 | mm | 0.16 | printed | size of the image sensor in the text, description of the examples |
| height_y | image height in y, sign left out | (0, ±20.34), mean of the two | 1.2 | mm | 0.12 | printed | size of the image sensor in the text, description of the examples |
| focal_length_y | focal length in the plane of the drawing, from a ray 0.01 mm beside the middle ray | middle of the stop | 2.9238 | mm | 0.088 | printed | list of Fx and Fy in the text |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.045 to
  0.077 mm (rms diameter).
- The patent prints the coefficient x^2 y^0 of free-form surface FFS3 as -1.2402e-2. With it the
  picture is not sharp. With -1.2402e-1 it is sharp in all three settings, so the power of ten is
  a misprint, and the corrected number is used.
- Focal lengths: the text prints 2.9238 and 3.2616 mm as Fx and Fy for this setting, and 3.927 (x)
  and 2.941 mm (y, in the plane of the drawing) were traced. Which of the two printed numbers
  belongs to which direction changes from example to example. The focal length at the top comes
  from the sideways field angle and the sensor width, as in the text.
- The other two zoom settings of this example are in the folders beside this one. The headings
  "wide-angle" and "telephoto" of the list of field angles are exchanged in the text; the field
  angles used here fit the focal lengths.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
