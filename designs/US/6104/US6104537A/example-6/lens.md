# Zoom lens with two folding freeform prisms, 50 to 150 mm equivalent

- lens: US6104537A/example-6
- source: US6104537A
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of the size 50 to 150 mm for a 35 mm camera, by Olympus, for small electronic cameras.
The front and the rear group are prisms with curved mirrors that fold the light. Ordinary lenses
between them move for the zoom.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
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
- Stop: surface 18.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 39, plane.

| position | d15 | d17 | d18 | d21 | entrance pupil diameter | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 0.68973 | 19.38914 | 9.83667 | 0.5 | 2.9 | 21 | 16.1 |
| 2 | 15.2735 | 4.80537 | 5.48609 | 4.85058 | not given | not given | not given |
| 3 | 19.57887 | 0.5 | 0.5 | 9.83667 | 5.3 | 7.3 | 5.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.011 | air | reference plane, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | 1.5163 / 64.10 | front prism, entrance face |
| 4 | coordinate break |  | 8.562 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | front prism, first mirror |
| 7 | coordinate break |  | -8.562 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | front prism, second mirror, same face as the entrance face |
| 10 | coordinate break |  | 5.588 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | front prism, exit face |
| 13 | coordinate break |  | 0.428 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | d15 | air | reference plane, no glass |
| 16 | sphere | -35.65 | 0.84 | 1.5163 / 64.10 |  |
| 17 | sphere | 23.402 | d17 | air |  |
| 18 | sphere | infinity | d18 | air | stop |
| 19 | sphere | 24.694 | 3.514 | 1.6500 / 46.09 |  |
| 20 | sphere | -7.393 | 1 | 1.7550 / 27.60 |  |
| 21 | sphere | -18.072 | d21 | air |  |
| 22 | XY polynomial | infinity | 7.254 | 1.5163 / 64.10 | rear prism, entrance face |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 0 | mirror | rear prism, first mirror |
| 25 | coordinate break |  | 0.957 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | 0 | mirror | rear prism, second mirror |
| 28 | coordinate break |  | -0.957 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 0 | air | rear prism, exit face, same face as the first mirror |
| 31 | coordinate break |  | 4.413 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | 1 | air | reference plane, no glass |
| 34 | sphere | infinity | 1.2 | 1.5477 / 62.90 | filter |
| 35 | sphere | infinity | 1 | 1.5163 / 64.10 | filter |
| 36 | sphere | infinity | 1 | air |  |
| 37 | sphere | infinity | 1 | 1.5163 / 64.10 | cover glass |
| 38 | sphere | infinity | 1.09 | air |  |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 | surface 22 | surface 24 | surface 27 | surface 30 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 2.5288E-03 | 2.7886E-03 | 2.5288E-03 | -1.0914E-02 | -9.5095E-03 | 4.3588E-03 | 1.4121E-02 | 4.3588E-03 |
| x^0 y^2 | -6.6068E-04 | -4.5628E-04 | -6.6068E-04 | -1.3578E-02 | -2.0423E-02 | 1.7076E-03 | 1.4332E-02 | 1.7076E-03 |
| x^2 y^1 | 4.6565E-05 | 4.9730E-05 | 4.6565E-05 | -3.3022E-05 | 3.6379E-04 | 1.9537E-04 | 1.4315E-04 | 1.9537E-04 |
| x^2 y^2 | -1.1557E-06 | -3.7261E-07 | -1.1557E-06 | 8.2452E-06 | -4.2870E-06 | 1.8174E-06 | 1.7817E-06 | 1.8174E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -15.315 | 0.54 | 0 | 0 | decenter first |
| 4 | 0 | 15.315 | -0.54 | 0 | 0 | tilts first |
| 5 | 0 | 0.032 | -30.53 | 0 | 0 | decenter first |
| 7 | 0 | -0.032 | 30.53 | 0 | 0 | tilts first |
| 8 | 0 | -15.315 | 0.54 | 0 | 0 | decenter first |
| 10 | 0 | 15.315 | -0.54 | 0 | 0 | tilts first |
| 11 | 0 | -25.788 | 56.65 | 0 | 0 | decenter first |
| 13 | 0 | 25.788 | -56.65 | 0 | 0 | tilts first |
| 14 | 0 | -26.692 | 64.65 | 0 | 0 | decenter first |
| 23 | 0 | 0 | -48.17 | 0 | 0 | decenter first |
| 25 | 0 | 0 | 48.17 | 0 | 0 | tilts first |
| 26 | 0 | -8.607 | -77.83 | 0 | 0 | decenter first |
| 28 | 0 | 8.607 | 77.83 | 0 | 0 | tilts first |
| 29 | 0 | 0 | -48.17 | 0 | 0 | decenter first |
| 31 | 0 | 0 | 48.17 | 0 | 0 | tilts first |
| 32 | 0 | -2.598 | -64.65 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge_1 | height x of the middle ray on the image | position 1, field (21, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_1 | height y of the middle ray on the image | position 1, field (0, 16.1) | 1.84 | mm | 0.055 | printed | text, image height |
| x_edge_3 | height x of the middle ray on the image | position 3, field (7.3, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_3 | height y of the middle ray on the image | position 3, field (0, 5.5) | 1.84 | mm | 0.055 | printed | text, image height |

## Printed but not compared

- Px/Py, P2/P3 and the other ratios of powers.

## Notes

- The half fields x and y in the table are in degrees. The "image height" 2.45 x 1.84 mm of the text
  is the half size.
- Position 2: the patent gives the spaces, but no field and no pupil. It is as sharp in the middle
  as the other two.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.005 mm (middle) to 0.024 mm (worst edge or corner) at position 1, and 0.004 mm (middle) to 0.019
  mm (worst edge or corner) at position 3, root mean square.
