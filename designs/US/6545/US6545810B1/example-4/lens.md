# Folded camera lens, one prism with three reflections, 8.0 mm, 43 x 33 degrees

- lens: US6545810B1/example-4
- source: US6545810B1
- example: Example 4, in text.md
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 7.96
- f_number: 4.5
- half_field_deg: 26.0
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens for a small video camera or a telephone. The light goes into a prism through a
curved face and is reflected three times inside; one curved face is both a mirror and the exit. A
plate stands in front of the prism. The faces are tilted and have no axis of symmetry, only a
plane. Filters and the cover glass of the sensor stand behind it. By Olympus, from the patent
"Image pickup optical system and image pickup apparatus using the same".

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
- Stop: surface 3.
- Entrance pupil diameter 1.785.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.31), (0, -16.31), (21.32, 0), (21.32,
  16.31), (21.32, -16.31).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.5 | 1.5163 / 64.2 | surface 1 in the patent |
| 2 | sphere | infinity | 0.75 | air | surface 2 in the patent |
| 3 | sphere | infinity | 0.815 | air | stop, surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.8940057 | 1.54 / 59.4 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.3875238 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -3.1730342 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0.9904917 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0 | air | surface 8 in the patent |
| 14 | sphere | infinity | 1.5 | 1.5163 / 64.2 | surface 9 in the patent |
| 15 | sphere | infinity | 0.75 | 1.5163 / 64.2 | surface 10 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.073954 | 0.014712 | -0.036544 | 0.014712 |
| x^0 y^2 | 0.055611 | 7.187700E-04 | -0.024606 | 7.187700E-04 |
| x^2 y^1 | -0.0093451 | -0.0033241 | -2.400000E-04 | -0.0033241 |
| x^0 y^3 | -0.0022062 | -3.454900E-04 | 7.861300E-04 | -3.454900E-04 |
| x^4 y^0 |  |  | 1.216900E-04 |  |
| x^2 y^2 |  |  | 9.166900E-04 |  |
| x^0 y^4 |  |  | 2.295200E-04 |  |
| x^4 y^1 |  |  | 4.701300E-05 |  |
| x^2 y^3 |  |  | 7.338300E-05 |  |
| x^0 y^5 |  |  | 1.842500E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -23.06 | 0 | 0 | decenter first |
| 6 | 0 | -0.7614073 | 59.76 | 0 | 0 | decenter first |
| 8 | 0 | 2.3898902 | -155.04 | 0 | 0 | decenter first |
| 10 | 0 | 1.1591804 | 155.04 | 0 | 0 | decenter first |
| 12 | 0 | 2.052872 | 7.61 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | the table |
| height_x | image height in x | (21.32, 0) | 1.95 | mm | 0.039 | printed | text, image size of the example |
| height_y | image height in y, mean of the two sides | (0, 16.31) and (0, -16.31) | 1.445 | mm | 0.053 | printed | text, image size of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.003 to 0.019 mm (rms diameter).
- Focal length: 8.00 mm in x and 7.92 mm in y, traced with rays close to the middle ray.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
