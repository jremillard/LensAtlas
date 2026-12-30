# Folded camera lens, one prism with three reflections, 5.2 mm, 43 x 33 degrees

- lens: US6545810B1/example-10
- source: US6545810B1
- example: Example 10, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.21
- f_number: 4.4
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
- Stop: surface 6.
- Entrance pupil diameter 1.785.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.31), (0, -16.31), (21.32, 0), (21.32,
  16.31), (21.32, -16.31).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | infinity | 3.4219942 | 1.8061 / 40.9 | surface 1 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -2.0991528 | mirror | mirror inside the prism, surface 2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 0 | 1.8061 / 40.9 | stop, surface 3 in the patent |
| 7 | XY polynomial | infinity | -2.6743046 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.9094758 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0 | air | surface 6 in the patent |
| 12 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 7 in the patent |
| 13 | sphere | infinity | 0.4 | 1.5163 / 64.1 | surface 8 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.01713 | 0.012173 | -0.034769 | 0.012173 |
| x^0 y^2 | 0.041666 | 0.02041 | -0.03988 | 0.02041 |
| x^2 y^1 | -0.0025957 | 5.890000E-04 | 0.0018126 | 5.890000E-04 |
| x^0 y^3 | -0.0078013 | -0.0011783 | 2.596300E-04 | -0.0011783 |
| x^4 y^0 | -0.0021507 | -9.727600E-04 | 2.768800E-04 | -9.727600E-04 |
| x^2 y^2 | -0.0029032 | -3.643400E-04 | -2.404200E-04 | -3.643400E-04 |
| x^0 y^4 | -9.015300E-04 | -1.488200E-04 | 1.014800E-04 | -1.488200E-04 |
| x^4 y^1 | 1.892100E-04 | 1.776700E-04 | -1.772600E-05 | 1.776700E-04 |
| x^2 y^3 | 3.724300E-04 | 3.578700E-04 | 1.309000E-04 | 3.578700E-04 |
| x^0 y^5 |  |  | -1.275300E-04 |  |
| x^4 y^2 | -1.083200E-04 | 1.291600E-04 | -6.624700E-04 | 1.291600E-04 |
| x^2 y^4 | -7.492300E-05 | 2.553800E-04 | -9.768600E-04 | 2.553800E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -12.42 | 0 | 0 | decenter first |
| 3 | 0 | -0.4095748 | 47.53 | 0 | 0 | decenter first |
| 5 | 0 | 1.8051189 | -154.3 | 0 | 0 | decenter first |
| 8 | 0 | 0.7162345 | 154.3 | 0 | 0 | decenter first |
| 10 | 0 | 0.4136417 | 11.45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | the table |
| height_x | image height in x | (21.32, 0) | 1.95 | mm | 0.039 | printed | text, image size of the example |
| height_y | image height in y, mean of the two sides | (0, 16.31) and (0, -16.31) | 1.465 | mm | 0.029 | printed | text, image size of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The first surface is tilted by 12.42 degrees against the light from the middle of the object. Surface 1
  is only this tilt.
- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.004 to 0.016 mm (rms diameter).
- Focal length: 5.26 mm in x and 5.15 mm in y, traced with rays close to the middle ray.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
