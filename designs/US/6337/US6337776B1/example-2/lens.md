# Folded camera lens with a freeform prism, 7.72 mm, F/7

- lens: US6337776B1/example-2
- source: US6337776B1
- example: Example 2, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 7.72
- f_number: 7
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
- Entrance pupil diameter 1.103.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.7), (0, -14.7), (19.28, 0), (19.28, 14.7),
  (19.28, -14.7).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.12 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0.4143289 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.5753061 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1.9047236 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -1.2402348 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 8.0363795 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 1.7298881 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.035798 | -0.04046 | -0.035798 | 0.016074 |
| x^0 y^2 | -0.0041609 | -0.019572 | -0.0041609 | 0.015622 |
| x^2 y^1 | -0.0019712 | -7.334400E-04 | -0.0019712 | 0.0015736 |
| x^0 y^3 | -2.618000E-04 | -3.340600E-04 | -2.618000E-04 | 3.347400E-04 |
| x^4 y^0 | 6.303600E-04 |  | 6.303600E-04 |  |
| x^2 y^2 | -2.226800E-04 |  | -2.226800E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.15 | -0.62 | 0 | 0 | decenter first |
| 4 | 0 | -2.3746224 | 30.91 | 0 | 0 | decenter first |
| 6 | 0 | 1.8245303 | -30.91 | 0 | 0 | decenter first |
| 8 | 0 | -7.8910727 | 1.78 | 0 | 0 | decenter first |
| 10 | 0 | 14.8179289 | 27.93 | 0 | 0 | decenter first |
| 12 | 0 | -12.5110273 | -27.93 | 0 | 0 | decenter first |
| 14 | 0 | 14.3479611 | 1.65 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x, sign left out | (19.28, 0) | 2.45 | mm | 0.245 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, ±14.7), mean of the two | 1.84 | mm | 0.092 | printed | text, description of the examples |
| focal_length_x | focal length in x, from a ray 0.01 mm beside the middle ray | middle of the stop | 8.4 | mm | 0.34 | printed | text, description of the examples |
| focal_length_y | focal length in y, from a ray 0.01 mm beside the middle ray | middle of the stop | 7.1 | mm | 0.14 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.006 to
  0.064 mm (rms diameter).
- A face that is used more than once has a row for each pass: the light enters through a face that
  then works as a mirror, and it leaves through another face that was a mirror before.
- Entrance pupil diameter: not printed, 1.1 mm from the printed F-number 7 and the mean of the two
  printed focal lengths.
- Focal length in x: the text prints 8.4 mm, 8.121 mm was traced. The image height in x comes out
  8 % larger than printed.
- The focal length at the top is the mean (square root of the product) of the two printed ones,
  8.4 and 7.1 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
