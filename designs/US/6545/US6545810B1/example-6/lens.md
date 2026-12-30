# Folded camera lens, one prism with three reflections, 4.1 mm, 58 x 45 degrees

- lens: US6545810B1/example-6
- source: US6545810B1
- example: Example 6, in text.md
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 3
- half_field_deg: 34.7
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
- Stop: surface 3.
- Entrance pupil diameter 1.35.
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.36), (0, -22.36), (29.12, 0), (29.12,
  22.36), (29.12, -22.36).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 6.318 | 1 | 1.4875 / 70.2 | surface 1 in the patent |
| 2 | sphere | 3.184 | 3 | air | surface 2 in the patent |
| 3 | sphere | infinity | 0.981 | air | stop, surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 4.0194138 | 1.54 / 59.4 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.772175 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -4.1450229 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 1.7842266 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0 | air | surface 8 in the patent |
| 14 | sphere | infinity | 1.5 | 1.5163 / 64.2 | surface 9 in the patent |
| 15 | sphere | infinity | 0.75 | 1.5163 / 64.2 | surface 10 in the patent |
| 16 | sphere | infinity | 0.5 | air | surface 11 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.037356 | 0.0087982 | -0.036681 | 0.0087982 |
| x^0 y^2 | 0.021413 | 8.882600E-05 | -0.028297 | 8.882600E-05 |
| x^2 y^1 | -0.0078354 | -0.0018466 | -3.484300E-04 | -0.0018466 |
| x^0 y^3 | 2.078400E-04 | 3.790300E-04 | 6.755000E-04 | 3.790300E-04 |
| x^4 y^0 | 1.254800E-04 | 2.662300E-04 | -8.218200E-05 | 2.662300E-04 |
| x^2 y^2 | -0.0013047 | -3.229800E-04 | 4.399400E-04 | -3.229800E-04 |
| x^0 y^4 | 1.566800E-05 | 3.029300E-05 | -2.781200E-05 | 3.029300E-05 |
| x^4 y^1 |  |  | 1.822300E-05 |  |
| x^2 y^3 | 5.471700E-04 | 3.008700E-05 | 1.298000E-06 | 3.008700E-05 |
| x^0 y^5 | -1.501800E-04 | -3.355600E-06 | 7.201300E-06 | -3.355600E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -27.55 | 0 | 0 | decenter first |
| 6 | 0 | -1.2655761 | 67.82 | 0 | 0 | decenter first |
| 8 | 0 | 3.3434729 | -147.04 | 0 | 0 | decenter first |
| 10 | 0 | 1.2971316 | 147.04 | 0 | 0 | decenter first |
| 12 | 0 | 1.772339 | 24.11 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | the table |
| height_x | image height in x | (29.12, 0) | 2.015 | mm | 0.05 | printed | text, image size of the example |
| height_y | image height in y, mean of the two sides | (0, 22.36) and (0, -22.36) | 1.52 | mm | 0.035 | printed | text, image size of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.004 to 0.056 mm (rms diameter).
- Focal length: 4.06 mm in x and 4.04 mm in y, traced with rays close to the middle ray.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
