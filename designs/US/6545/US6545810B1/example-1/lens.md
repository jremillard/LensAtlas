# Folded camera lens, one prism with three reflections, 8.2 mm, 43 x 33 degrees

- lens: US6545810B1/example-1
- source: US6545810B1
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 8.24
- f_number: 4.6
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
| 1 | sphere | infinity | 0.803 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.7381909 | 1.8061 / 40.9 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.8655719 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.6278991 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 4.8773402 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0 | air | surface 6 in the patent |
| 12 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 7 in the patent |
| 13 | sphere | infinity | 0.4 | 1.5163 / 64.1 | surface 8 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.03609 | 0.017622 | -0.040459 | 0.017622 |
| x^0 y^2 | 0.013831 | 0.025299 | -0.044848 | 0.025299 |
| x^2 y^1 | 0.001572 | 2.476000E-04 | 4.011400E-04 | 2.476000E-04 |
| x^0 y^3 | -0.0073679 | -8.455900E-04 | 5.286700E-04 | -8.455900E-04 |
| x^4 y^0 |  |  | -1.020400E-04 |  |
| x^2 y^2 |  |  | -2.507300E-04 |  |
| x^0 y^4 |  |  | -1.052200E-04 |  |
| x^4 y^1 |  |  | 4.300500E-06 |  |
| x^2 y^3 |  |  | 2.152900E-05 |  |
| x^0 y^5 |  |  | 1.272200E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -15.34 | 0 | 0 | decenter first |
| 4 | 0 | -0.4058372 | 56.08 | 0 | 0 | decenter first |
| 6 | 0 | 2.0463503 | -150.73 | 0 | 0 | decenter first |
| 8 | 0 | 0.8729571 | 150.73 | 0 | 0 | decenter first |
| 10 | 0 | 0.2812358 | 16.15 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | the table |
| height_x | image height in x | (21.32, 0) | 1.915 | mm | 0.094 | printed | text, image size of the example |
| height_y | image height in y, mean of the two sides | (0, 16.31) and (0, -16.31) | 1.465 | mm | 0.071 | printed | text, image size of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.004 to 0.032 mm (rms diameter).
- Focal length: 8.30 mm in x and 8.19 mm in y, traced with rays close to the middle ray.
- Misprint: a coefficient of the third free-form surface is labeled C_18 and stands between C_14
  and C_17. It is read as C_16.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
