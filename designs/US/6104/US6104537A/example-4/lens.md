# Zoom lens with two folding freeform prisms, 24 to 50 mm equivalent

- lens: US6104537A/example-4
- source: US6104537A
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of the size 24 to 50 mm for a 35 mm camera, by Olympus, for small electronic cameras.
The front and the rear group are prisms with curved mirrors that fold the light. Ordinary lenses
between them move for the zoom.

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
- Stop: surface 16.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 37, plane.

| position | d15 | d20 | d22 | entrance pupil diameter | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 14.15419 | 0.5 | 0.5 | 1.2 | 35.8 | 28.4 |
| 2 | 4.00739 | 8.00395 | 3.14286 | 1.2 | 13.9 | 10.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | reference plane, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 129.3 | 0 | 1.8830 / 40 | front prism, entrance face |
| 4 | coordinate break |  | 3.55 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | front prism, first mirror |
| 7 | coordinate break |  | -3.55 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | 129.3 | 0 | mirror | front prism, second mirror, same face as the entrance face |
| 10 | coordinate break |  | 2.54 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | 8.37 | 0 | air | front prism, exit face |
| 13 | coordinate break |  | 0.18 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | d15 | air | reference plane, no glass |
| 16 | sphere | 7.2 | 0.8 | 1.8052 / 25.4 | stop |
| 17 | sphere | 42.47 | 3.53 | air |  |
| 18 | sphere | 14.78 | 1.2 | 1.5471 / 64.8 |  |
| 19 | sphere | -3.91 | 0.8 | 1.8052 / 25.4 |  |
| 20 | sphere | -11.47 | d20 | air |  |
| 21 | sphere | -125.61 | 0.8 | 1.8052 / 25.4 |  |
| 22 | sphere | 6.79 | d22 | air |  |
| 23 | sphere | infinity | 0 | air | reference plane, no glass |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 0 | 1.8830 / 40.7 | rear prism, entrance face |
| 26 | coordinate break |  | 3.82 |  |  |
| 27 | coordinate break |  | 0 |  |  |
| 28 | even asphere | 66.19 | 0 | mirror | rear prism, first mirror |
| 29 | coordinate break |  | -0.85 |  |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | infinity | 0 | mirror | rear prism, second mirror |
| 32 | coordinate break |  | 0.85 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | even asphere | 66.19 | 0 | air | rear prism, exit face, same face as the first mirror |
| 35 | coordinate break |  | 3.59 |  |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 9.2591E-06 | -2.0407E-08 |
| 9 | 0 | 9.2591E-06 | -2.0407E-08 |
| 12 | 0 | -1.5177E-04 | -1.4773E-06 |
| 28 | 0 | -9.6320E-05 | 2.5878E-07 |
| 34 | 0 | -9.6320E-05 | 2.5878E-07 |

| term | surface 6 | surface 25 | surface 31 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 4.7644E-03 | 4.1973E-02 | 2.2725E-02 |
| x^0 y^2 | 7.9668E-03 | 5.7544E-02 | 1.7425E-02 |
| x^2 y^1 | 1.8620E-04 | 8.9294E-04 | -1.2322E-05 |
| x^0 y^3 | 1.1773E-04 | 1.9313E-03 | -7.3554E-05 |
| x^4 y^0 | -2.2031E-06 | -1.1740E-04 | -3.5691E-05 |
| x^2 y^2 | -9.1492E-06 | -1.1289E-04 | -2.3891E-04 |
| x^0 y^4 | 2.3697E-05 | -2.7649E-04 | -8.2608E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.08 | -0.41 | 0 | 0 | decenter first |
| 4 | 0 | 5.08 | 0.41 | 0 | 0 | tilts first |
| 5 | 0 | -0.68 | -25.17 | 0 | 0 | decenter first |
| 7 | 0 | 0.68 | 25.17 | 0 | 0 | tilts first |
| 8 | 0 | -5.08 | -0.41 | 0 | 0 | decenter first |
| 10 | 0 | 5.08 | 0.41 | 0 | 0 | tilts first |
| 11 | 0 | -7.36 | 48.27 | 0 | 0 | decenter first |
| 13 | 0 | 7.36 | -48.27 | 0 | 0 | tilts first |
| 14 | 0 | -7.21 | 50.53 | 0 | 0 | decenter first |
| 24 | 0 | 0 | 1.66 | 0 | 0 | decenter first |
| 26 | 0 | 0 | -1.66 | 0 | 0 | tilts first |
| 27 | 0 | 0.5 | -37.11 | 0 | 0 | decenter first |
| 29 | 0 | -0.5 | 37.11 | 0 | 0 | tilts first |
| 30 | 0 | -4.03 | -60.06 | 0 | 0 | decenter first |
| 32 | 0 | 4.03 | 60.06 | 0 | 0 | tilts first |
| 33 | 0 | 0.5 | -37.11 | 0 | 0 | decenter first |
| 35 | 0 | -0.5 | 37.11 | 0 | 0 | tilts first |
| 36 | 0 | 0.38 | -50.53 | 0 | 0 | decenter first |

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
  0.003 mm (middle) to 0.009 mm (worst edge or corner) at position 1, and 0.001 mm (middle) to 0.003
  mm (worst edge or corner) at position 2, root mean square.
