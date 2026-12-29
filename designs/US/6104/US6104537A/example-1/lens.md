# Zoom lens with a folding freeform prism, 24 to 50 mm equivalent

- lens: US6104537A/example-1
- source: US6104537A
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of the size 24 to 50 mm for a 35 mm camera, by Olympus, for small electronic cameras.
The front group is a prism with curved mirrors that folds the light, the groups behind it are
ordinary lenses that move.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K = 0 is a sphere.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j.
  In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²), C15
  (y⁴), C17 (x⁴y), C19 (x²y³), C21 (y⁵).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.
- The patent gives the place of each surface (Y, Z) and its turn α from a reference plane. So each
  surface has a coordinate break to its place and one back. α has the opposite sign here; only so
  the light passes the middle of the stop and of the image.

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 21, plane.

| position | d15 | d20 | entrance pupil diameter | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|
| 1 | 11.89396 | 9.20829 | 1.2 | 35.8 | 28.4 |
| 2 | 0.5 | 16.63704 | 1.2 | 13.9 | 10.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -1.7 | air | reference plane, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -2769.27 | 0 | 1.5163 / 64.1 | front prism, entrance face |
| 4 | coordinate break |  | 5.6 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | front prism, first mirror |
| 7 | coordinate break |  | -5.6 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -2769.27 | 0 | mirror | front prism, second mirror, same face as the entrance face |
| 10 | coordinate break |  | 0.78 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | front prism, exit face |
| 13 | coordinate break |  | 0.84 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | d15 | air | stop |
| 16 | sphere | 46.51 | 3.23 | 1.6575 / 53.8 |  |
| 17 | sphere | -11.26 | 0.1 | air |  |
| 18 | sphere | 9.69 | 4.67 | 1.5549 / 64.2 |  |
| 19 | sphere | -8.83 | 1 | 1.7550 / 27.6 |  |
| 20 | sphere | 79.94 | d20 | air |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | 4.4554E-05 |
| 9 | 0 | 4.4554E-05 |

| term | surface 6 | surface 12 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 1.4639E-02 | 2.5970E-02 |
| x^0 y^2 | 1.2299E-02 | 2.4134E-02 |
| x^2 y^1 | 6.2722E-04 | -2.7086E-03 |
| x^0 y^3 | 6.7146E-04 | -3.0262E-03 |
| x^4 y^0 | -4.5261E-05 | 1.9605E-04 |
| x^2 y^2 | -1.6407E-04 | 9.8904E-04 |
| x^0 y^4 | 4.5154E-05 | 8.2500E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.52 | 25.74 | 0 | 0 | decenter first |
| 4 | 0 | 3.52 | -25.74 | 0 | 0 | tilts first |
| 5 | 0 | -0.64 | -8.92 | 0 | 0 | decenter first |
| 7 | 0 | 0.64 | 8.92 | 0 | 0 | tilts first |
| 8 | 0 | -3.52 | 25.74 | 0 | 0 | decenter first |
| 10 | 0 | 3.52 | -25.74 | 0 | 0 | tilts first |
| 11 | 0 | -7.39 | 89.55 | 0 | 0 | decenter first |
| 13 | 0 | 7.39 | -89.55 | 0 | 0 | tilts first |
| 14 | 0 | -10.14 | 72.86 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge_1 | height x of the middle ray on the image | position 1, field (35.8, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_1 | height y of the middle ray on the image | position 1, field (0, 28.4) | 1.84 | mm | 0.055 | printed | text, image height |
| x_edge_2 | height x of the middle ray on the image | position 2, field (13.9, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_2 | height y of the middle ray on the image | position 2, field (0, 10.5) | 1.84 | mm | 0.055 | printed | text, image height |

## Printed but not compared

- Px/Py, P2/P3 and the other ratios of powers.
- The curves of the aberrations in the drawings.

## Notes

- The half fields x and y in the table are in degrees. The "image height" 2.45 x 1.84 mm of the text
  is the half size.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.012 mm (middle) to 0.053 mm (worst edge or corner) at position 1, and 0.003 mm (middle) to 0.080
  mm (worst edge or corner) at position 2, root mean square.
