# Folded camera lens, one prism with three reflections, 5.1 mm, 43 x 33 degrees

- lens: US6545810B1/example-7
- source: US6545810B1
- example: Example 7, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.12
- f_number: 4.3
- half_field_deg: 26.0
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens for a small video camera or a telephone. The light goes into a prism through a
curved face and is reflected three times inside; one curved face is both a mirror and the exit.
The faces are tilted and have no axis of symmetry, only a plane. Filters and the cover glass of
the sensor stand behind it. By Olympus, from the patent "Image pickup optical system and image
pickup apparatus using the same".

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
  with c = 1/radius. The patent numbers the coefficients C_j by the order x and y: C_5 y², C_6 xy,
  C_7 x², C_8 y³, C_9 xy², C_10 x²y, C_11 x³, C_12 y⁴ and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.785.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.31), (0, -16.31), (21.32, 0), (21.32,
  16.31), (21.32, -16.31).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.294 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 3.1341635 | 1.5638 / 60.7 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.8468048 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.4752231 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.8921604 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0 | air | surface 6 in the patent |
| 12 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 7 in the patent |
| 13 | sphere | infinity | 0.4 | 1.5163 / 64.1 | surface 8 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.096408 | 0.0057259 | -0.02724 | 0.0057259 |
| x^0 y^2 | 0.05855 | -0.010191 | -0.0067777 | -0.010191 |
| x^2 y^1 | -0.0077195 | -0.0028707 | -4.618000E-04 | -0.0028707 |
| x^0 y^3 |  | -2.599400E-04 | 1.106000E-04 | -2.599400E-04 |
| x^4 y^0 |  | -1.340600E-04 | 4.990300E-04 | -1.340600E-04 |
| x^2 y^2 | -0.0020262 | -8.992300E-04 | 0.0023164 | -8.992300E-04 |
| x^0 y^4 |  | -2.082800E-04 | 0.0010032 | -2.082800E-04 |
| x^4 y^1 | -6.515900E-04 | -1.977400E-04 | -4.392100E-05 | -1.977400E-04 |
| x^2 y^3 | -0.0016058 | 2.945800E-05 | 7.757300E-05 | 2.945800E-05 |
| x^0 y^5 |  |  | 4.916700E-05 |  |
| x^6 y^0 |  |  | 3.470300E-05 |  |
| x^4 y^2 | 0.0018236 | 1.281400E-05 | 1.354000E-04 | 1.281400E-05 |
| x^2 y^4 | -0.0018786 | -6.779400E-06 | 2.206600E-04 | -6.779400E-06 |
| x^0 y^6 |  |  | 2.602200E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -18.01 | 0 | 0 | decenter first |
| 4 | 0 | -0.6319962 | 55.19 | 0 | 0 | decenter first |
| 6 | 0 | 1.7696305 | -150.82 | 0 | 0 | decenter first |
| 8 | 0 | 0.644632 | 150.82 | 0 | 0 | decenter first |
| 10 | 0 | 0.711839 | 14.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | the table |
| height_x | image height in x | (21.32, 0) | 1.95 | mm | 0.039 | printed | text, image size of the example |
| height_y | image height in y, mean of the two sides | (0, 16.31) and (0, -16.31) | 1.465 | mm | 0.029 | printed | text, image size of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.007 to 0.014 mm (rms diameter).
- Focal length: 5.15 mm in x and 5.10 mm in y, traced with rays close to the middle ray.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
