# Folded camera lens, one prism with three reflections, 8.0 mm, 43 x 33 degrees

- lens: US6545810B1/example-5
- source: US6545810B1
- example: Example 5, in text.md
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 8.02
- f_number: 4.5
- half_field_deg: 26.0
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens for a small video camera or a telephone. The light goes into a prism through a
curved face and is reflected three times inside; one curved face is both a mirror and the exit. A
weak lens stands in front of the prism. The faces are tilted and have no axis of symmetry, only a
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
- Stop: surface 7.
- Entrance pupil diameter 1.785.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.31), (0, -16.31), (21.32, 0), (21.32,
  16.31), (21.32, -16.31).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.409 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 4.056 | 0.8585228 | 1.5163 / 64.1 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 7.976 | 0.7810683 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0.443 | air | stop, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.6707469 | 1.54 / 59.4 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -1.294259 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -1.7627598 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.4854718 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 9 in the patent |
| 18 | sphere | infinity | 1.5 | 1.5163 / 64.1 | surface 10 in the patent |
| 19 | sphere | infinity | 0.75 | 1.5163 / 64.1 | surface 11 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.096598 | 0.016474 | -0.02866 | 0.016474 |
| x^0 y^2 | 0.075879 | 0.0039221 | -0.021565 | 0.0039221 |
| x^2 y^1 | -0.0064546 | -8.637300E-04 | 5.426200E-04 | -8.637300E-04 |
| x^0 y^3 | -0.0062172 | -8.304300E-04 | -4.407900E-04 | -8.304300E-04 |
| x^4 y^0 |  |  | 0.0011026 |  |
| x^2 y^2 |  |  | 0.001266 |  |
| x^0 y^4 |  |  | 5.644000E-04 |  |
| x^4 y^1 |  |  | -5.960400E-05 |  |
| x^2 y^3 |  |  | 1.329700E-04 |  |
| x^0 y^5 |  |  | -2.458100E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.78 | 19.47 | 0 | 0 | decenter first |
| 4 | 0 | -0.0252891 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -0.2022235 | -19.47 | 0 | 0 | decenter first |
| 8 | 0 | 0.032 | 4.32 | 0 | 0 | decenter first |
| 10 | 0 | 0.1593046 | 43.47 | 0 | 0 | decenter first |
| 12 | 0 | 1.4844964 | -157.57 | 0 | 0 | decenter first |
| 14 | 0 | 0.8783587 | 157.57 | 0 | 0 | decenter first |
| 16 | 0 | 1.6306959 | -6.46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | the table |
| height_x | image height in x | (21.32, 0) | 1.945 | mm | 0.13 | printed | text, image size of the example |
| height_y | image height in y, mean of the two sides | (0, 16.31) and (0, -16.31) | 1.455 | mm | 0.096 | printed | text, image size of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.004 to 0.015 mm (rms diameter).
- Focal length: 8.06 mm in x and 7.99 mm in y, traced with rays close to the middle ray.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
