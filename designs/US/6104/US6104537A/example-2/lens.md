# Zoom lens with a folding freeform prism, 24 to 50 mm equivalent

- lens: US6104537A/example-2
- source: US6104537A
- example: Example 2, in text.md
- type: camera lens
- elements: 5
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
- Image: surface 23, plane.

| position | d15 | d20 | d22 | entrance pupil diameter | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 9.47422 | 3.21536 | 4.87491 | 1.2 | 35.8 | 28.4 |
| 2 | 0.5 | 16.56449 | 0.5 | 1.2 | 13.9 | 10.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.38 | air | reference plane, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 457.3 | 0 | 1.8830 / 40.7 | front prism, entrance face |
| 4 | coordinate break |  | 3.86 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | front prism, first mirror |
| 7 | coordinate break |  | -3.86 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | 457.3 | 0 | mirror | front prism, second mirror, same face as the entrance face |
| 10 | coordinate break |  | 2.97 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | front prism, exit face |
| 13 | coordinate break |  | 6.84 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | d15 | air | stop |
| 16 | sphere | 233.43 | 2.1 | 1.6200 / 60.3 |  |
| 17 | sphere | -10.01 | 0.1 | air |  |
| 18 | sphere | 15.82 | 3.82 | 1.4870 / 70.4 |  |
| 19 | sphere | -7.99 | 1 | 1.6200 / 50.0 |  |
| 20 | sphere | -49.99 | d20 | air |  |
| 21 | sphere | 7.49 | 2.11 | 1.5163 / 64.1 |  |
| 22 | sphere | 41.62 | d22 | air |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | 3.3636E-06 |
| 9 | 0 | 3.3636E-06 |

| term | surface 6 | surface 12 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -1.8070E-03 | 6.9325E-02 |
| x^0 y^2 | -1.1666E-03 | 7.2242E-02 |
| x^2 y^1 | 1.1431E-04 | 0 |
| x^0 y^3 | 6.4336E-05 | 0 |
| x^4 y^0 | 2.4771E-06 | 0 |
| x^2 y^2 | 5.5161E-06 | 0 |
| x^0 y^4 | 1.2749E-05 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.31 | -4.46 | 0 | 0 | decenter first |
| 4 | 0 | 5.31 | 4.46 | 0 | 0 | tilts first |
| 5 | 0 | 0.13 | -28.15 | 0 | 0 | decenter first |
| 7 | 0 | -0.13 | 28.15 | 0 | 0 | tilts first |
| 8 | 0 | -5.31 | -4.46 | 0 | 0 | decenter first |
| 10 | 0 | 5.31 | 4.46 | 0 | 0 | tilts first |
| 11 | 0 | -8.34 | 44.97 | 0 | 0 | decenter first |
| 13 | 0 | 8.34 | -44.97 | 0 | 0 | tilts first |
| 14 | 0 | -15.49 | 46.21 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge_1 | height x of the middle ray on the image | position 1, field (35.8, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_1 | height y of the middle ray on the image | position 1, field (0, 28.4) | 1.84 | mm | 0.055 | printed | text, image height |
| x_edge_2 | height x of the middle ray on the image | position 2, field (13.9, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_2 | height y of the middle ray on the image | position 2, field (0, 10.5) | 1.84 | mm | 0.055 | printed | text, image height |

## Printed but not compared

- Px/Py, P2/P3 and the other ratios of powers.

## Notes

- The half fields x and y in the table are in degrees. The "image height" 2.45 x 1.84 mm of the text
  is the half size.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.009 mm (middle) to 0.024 mm (worst edge or corner) at position 1, and 0.007 mm (middle) to 0.054
  mm (worst edge or corner) at position 2, root mean square.
