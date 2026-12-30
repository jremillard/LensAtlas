# Folded camera lens with a freeform prism, 7.35 mm, F/2.8

- lens: US6337776B1/example-1
- source: US6337776B1
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 7.35
- f_number: 2.8
- half_field_deg: 23.6
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens made of a single plastic prism. The light is folded four times inside it, and free
curved faces form the picture. By Olympus, from the patent "Prism optical system".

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
- Entrance pupil diameter 2.623.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.7), (0, -14.7), (19.28, 0), (19.28, 14.7),
  (19.28, -14.7).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.04 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 1.6567748 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -2.1754327 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 2.4199804 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -1.5330198 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 2.051651 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 0.9257403 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0034651 | -0.025528 | -0.0034651 | 0.030058 | 0.041095 | 0.030058 |
| x^0 y^2 | -0.001735 | -0.019112 | -0.001735 | 0.0037741 | 0.020052 | 0.0037741 |
| x^2 y^1 | -0.0059634 | -0.0032202 | -0.0059634 | -0.005804 | -0.0040416 | -0.005804 |
| x^0 y^3 | -1.820500E-04 | -4.074400E-04 | -1.820500E-04 | 7.794000E-04 | 0.0025774 | 7.794000E-04 |
| x^4 y^0 | -0.0012948 | -2.269200E-04 | -0.0012948 | -0.0019929 | -6.466500E-04 | -0.0019929 |
| x^2 y^2 | 3.736200E-04 | 4.125000E-04 | 3.736200E-04 | 1.915900E-04 | -8.325700E-04 | 1.915900E-04 |
| x^0 y^4 | 4.213800E-05 | 9.065400E-05 | 4.213800E-05 | -3.559300E-05 | -1.263000E-05 | -3.559300E-05 |
| x^4 y^1 | 2.463800E-05 | 8.388200E-05 | 2.463800E-05 | -3.450300E-06 | 2.242700E-05 | -3.450300E-06 |
| x^2 y^3 | -3.484100E-05 | 2.304100E-04 | -3.484100E-05 | -7.048000E-05 | -1.211100E-04 | -7.048000E-05 |
| x^0 y^5 | -6.185300E-06 | -4.580800E-05 | -6.185300E-06 | -6.927500E-06 | -5.602600E-05 | -6.927500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.53 | 1.35 | 0 | 0 | decenter first |
| 4 | 0 | -1.5413946 | 26.95 | 0 | 0 | decenter first |
| 6 | 0 | 0.6231313 | -26.95 | 0 | 0 | decenter first |
| 8 | 0 | 4.6983183 | -0.1 | 0 | 0 | decenter first |
| 10 | 0 | 1.4969136 | 27.56 | 0 | 0 | decenter first |
| 12 | 0 | -0.6177606 | -27.56 | 0 | 0 | decenter first |
| 14 | 0 | 1.5805711 | 1.63 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (19.28, 0) | 2.45 | mm | 0.123 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, ±14.7), mean of the two | 1.84 | mm | 0.092 | printed | text, description of the examples |
| focal_length_x | focal length in x, from a ray 0.01 mm beside the middle ray | middle of the stop | 7.6 | mm | 0.15 | printed | text, description of the examples |
| focal_length_y | focal length in y, from a ray 0.01 mm beside the middle ray | middle of the stop | 7.1 | mm | 0.14 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.026 to
  0.141 mm (rms diameter).
- A face that is used more than once has a row for each pass: the light enters through a face that
  then works as a mirror, and it leaves through another face that was a mirror before.
- Entrance pupil diameter: not printed, 2.62 mm from the printed F-number 2.8 and the mean of the
  two printed focal lengths.
- The focal length at the top is the mean (square root of the product) of the two printed ones,
  7.6 and 7.1 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
