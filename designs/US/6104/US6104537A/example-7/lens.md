# Zoom lens with two folding freeform prisms, 35 to 105 mm equivalent

- lens: US6104537A/example-7
- source: US6104537A
- example: Example 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of the size 35 to 105 mm for a 35 mm camera, by Olympus, for small electronic cameras.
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
- Stop: surface 20.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 41, plane.

| position | d15 | d19 | d20 | d23 | entrance pupil diameter | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 1.65045 | 8.34577 | 4.80672 | 0.5 | 1.9 | 26.3 | 20.3 |
| 2 | 7.75545 | 2.24076 | 2.80119 | 2.50553 | not given | not given | not given |
| 3 | 9.89621 | 0.1 | 0.5 | 4.80673 | 3.7 | 9.4 | 7.1 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.484 | air | reference plane, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 383.817 | 0 | 1.5163 / 64.10 | front prism, entrance face |
| 4 | coordinate break |  | 7.737 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | front prism, first mirror |
| 7 | coordinate break |  | -7.737 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | 383.817 | 0 | mirror | front prism, second mirror, same face as the entrance face |
| 10 | coordinate break |  | 6.515 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | front prism, exit face |
| 13 | coordinate break |  | 0.574 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | d15 | air | reference plane, no glass |
| 16 | sphere | 24.548 | 0.84 | 1.6658 / 52.71 |  |
| 17 | sphere | 3.921 | 5.605 | air |  |
| 18 | sphere | -4.217 | 1 | 1.5313 / 51.60 |  |
| 19 | sphere | -4.321 | d19 | air |  |
| 20 | sphere | infinity | d20 | air | stop |
| 21 | sphere | 45.901 | 2.035 | 1.6215 / 60.01 |  |
| 22 | sphere | -4.771 | 1 | 1.7550 / 27.60 |  |
| 23 | sphere | -7.439 | d23 | air |  |
| 24 | XY polynomial | infinity | 5.276 | 1.5163 / 64.10 | rear prism, entrance face |
| 25 | coordinate break |  | 0 |  |  |
| 26 | even asphere | 29036.005 | 0 | mirror | rear prism, first mirror |
| 27 | coordinate break |  | 0.057 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | infinity | 0 | mirror | rear prism, second mirror |
| 30 | coordinate break |  | -0.057 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | even asphere | 29036.005 | 0 | air | rear prism, exit face, same face as the first mirror |
| 33 | coordinate break |  | 3.499 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity | 1 | air | reference plane, no glass |
| 36 | sphere | infinity | 1.2 | 1.5477 / 62.90 | filter |
| 37 | sphere | infinity | 1 | 1.5163 / 64.10 | filter |
| 38 | sphere | infinity | 1 | air |  |
| 39 | sphere | infinity | 1 | 1.5163 / 64.10 | cover glass |
| 40 | sphere | infinity | 1.09 | air |  |
| 41 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -3.3833E-07 | 2.5259E-09 |
| 9 | 0 | -3.3833E-07 | 2.5259E-09 |
| 26 | 0 | -2.0433E-05 | 2.6257E-07 |
| 32 | 0 | -2.0433E-05 | 2.6257E-07 |

| term | surface 6 | surface 12 | surface 24 | surface 29 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.0383E-03 | -2.8752E-02 | -1.0502E-02 | 5.0336E-03 |
| x^0 y^2 | 3.0650E-03 | -3.3213E-02 | -2.2166E-03 | 2.4488E-04 |
| x^2 y^1 | 1.1083E-05 | 6.7021E-05 | 1.3813E-04 | -5.5897E-05 |
| x^0 y^3 | 2.2629E-05 | 0 | 0 | -1.1110E-05 |
| x^4 y^0 | 4.4372E-06 | 3.6909E-05 | -6.7258E-04 | 8.7949E-05 |
| x^2 y^2 | 1.0259E-05 | 1.1907E-04 | -1.5203E-03 | 2.5924E-04 |
| x^0 y^4 | 4.8747E-06 | 5.8804E-05 | -7.8164E-04 | 1.0682E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.361 | 2.26 | 0 | 0 | decenter first |
| 4 | 0 | 9.361 | -2.26 | 0 | 0 | tilts first |
| 5 | 0 | -0.158 | -24.35 | 0 | 0 | decenter first |
| 7 | 0 | 0.158 | 24.35 | 0 | 0 | tilts first |
| 8 | 0 | -9.361 | 2.26 | 0 | 0 | decenter first |
| 10 | 0 | 9.361 | -2.26 | 0 | 0 | tilts first |
| 11 | 0 | -18.488 | 53.46 | 0 | 0 | decenter first |
| 13 | 0 | 18.488 | -53.46 | 0 | 0 | tilts first |
| 14 | 0 | -19.307 | 55 | 0 | 0 | decenter first |
| 25 | 0 | 0 | -45.25 | 0 | 0 | decenter first |
| 27 | 0 | 0 | 45.25 | 0 | 0 | tilts first |
| 28 | 0 | -6.524 | -71.05 | 0 | 0 | decenter first |
| 30 | 0 | 6.524 | 71.05 | 0 | 0 | tilts first |
| 31 | 0 | 0 | -45.25 | 0 | 0 | decenter first |
| 33 | 0 | 0 | 45.25 | 0 | 0 | tilts first |
| 34 | 0 | -2.087 | -55 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge_1 | height x of the middle ray on the image | position 1, field (26.3, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_1 | height y of the middle ray on the image | position 1, field (0, 20.3) | 1.84 | mm | 0.055 | printed | text, image height |
| x_edge_3 | height x of the middle ray on the image | position 3, field (9.4, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_3 | height y of the middle ray on the image | position 3, field (0, 7.1) | 1.84 | mm | 0.055 | printed | text, image height |

## Printed but not compared

- Px/Py, P2/P3 and the other ratios of powers.

## Notes

- The half fields x and y in the table are in degrees. The "image height" 2.45 x 1.84 mm of the text
  is the half size.
- Position 2: the patent gives the spaces, but no field and no pupil. It is as sharp in the middle
  as the other two.
- Surface 32: the patent prints 1.5163 / 64.10 behind this last face of the prism. It must be air.
  With glass there, the middle ray misses the middle of the image by 0.52 mm and the focus is about
  0.9 mm off. With air it is at 0.004 mm.
- Displacement (7): the letter Z is missing before 8.775.
- At position 1 the rays of the outermost corners do not all pass: for some, total reflection stops
  them.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.007 mm (middle) to 0.025 mm (worst edge or corner) at position 1, and 0.004 mm (middle) to 0.030
  mm (worst edge or corner) at position 3, root mean square.
