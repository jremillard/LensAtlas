# Folded camera of two freeform prisms, 5 mm

- lens: US6327094B1/example-8
- source: US6327094B1
- example: Example 8, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat camera lens for electronic cameras and endoscopes, by Olympus. It has no ordinary lens:
two plastic prisms with curved, freeform faces fold the light and form the picture. Some faces work
twice, once as a window and once as a mirror by total reflection. The stop lies between the prisms.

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
- Stop: surface 15.
- Entrance pupil diameter 1.78.
- Fields, field angle in deg as (x, y): (0, 0), (26.1, 0), (0, 20.2), (0, -20.2), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.83 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -29.44 | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 4.77 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | 3.14 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror |
| 10 | coordinate break |  | -3.14 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | first prism, exit face, same face as the first mirror |
| 13 | coordinate break |  | 8.79 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -44.21 | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 4.33 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | 0.89 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror |
| 24 | coordinate break |  | -0.89 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | second prism, exit face, same face as the first mirror |
| 27 | coordinate break |  | 2.45 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.4551E-03 | -6.5168E-03 | -4.4551E-03 | 9.1804E-03 | 2.8689E-02 | 9.1804E-03 |
| x^0 y^2 | 8.4100E-03 | 5.5139E-03 | 8.4100E-03 | -1.0658E-03 | 1.7448E-02 | -1.0658E-03 |
| x^2 y^1 | -3.6940E-04 | -1.8170E-03 | -3.6940E-04 | -1.3909E-03 | -1.0427E-03 | -1.3909E-03 |
| x^0 y^3 | 7.0459E-05 | -3.6638E-04 | 7.0459E-05 | -2.4668E-04 | -8.0146E-04 | -2.4668E-04 |
| x^4 y^0 | 1.3227E-04 | 1.6336E-04 | 1.3227E-04 | 3.5040E-04 | 1.7629E-04 | 3.5040E-04 |
| x^2 y^2 | -1.5807E-04 | -3.0325E-04 | -1.5807E-04 | -3.6768E-04 | -4.2072E-04 | -3.6768E-04 |
| x^0 y^4 | -5.4109E-05 | -1.5069E-04 | -5.4109E-05 | -4.5133E-05 | -2.0287E-04 | -4.5133E-05 |
| x^4 y^1 | -6.7127E-06 | -5.0878E-06 | -6.7127E-06 | -1.1357E-05 | 1.9390E-05 | -1.1357E-05 |
| x^2 y^3 | -1.3607E-05 | -4.6743E-05 | -1.3607E-05 | 3.5233E-05 | -3.7737E-05 | 3.5233E-05 |
| x^0 y^5 | -4.3109E-06 | -2.1747E-05 | -4.3109E-06 | 2.0976E-06 | -1.5378E-05 | 2.0976E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 11.12 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -11.12 | 0 | 0 | tilts first |
| 5 | 0 | -0.31 | 60.81 | 0 | 0 | decenter first |
| 7 | 0 | 0.31 | -60.81 | 0 | 0 | tilts first |
| 8 | 0 | 5.61 | 81.51 | 0 | 0 | decenter first |
| 10 | 0 | -5.61 | -81.51 | 0 | 0 | tilts first |
| 11 | 0 | -0.31 | 60.81 | 0 | 0 | decenter first |
| 13 | 0 | 0.31 | -60.81 | 0 | 0 | tilts first |
| 14 | 0 | 0.68 | 36.55 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 0.45 | 0 | 0 | decenter first |
| 18 | 0 | 0 | -0.45 | 0 | 0 | tilts first |
| 19 | 0 | -0.01 | 52.27 | 0 | 0 | decenter first |
| 21 | 0 | 0.01 | -52.27 | 0 | 0 | tilts first |
| 22 | 0 | 3.43 | 84.25 | 0 | 0 | decenter first |
| 24 | 0 | -3.43 | -84.25 | 0 | 0 | tilts first |
| 25 | 0 | -0.01 | 52.27 | 0 | 0 | decenter first |
| 27 | 0 | 0.01 | -52.27 | 0 | 0 | tilts first |
| 28 | 0 | -0.22 | 70.43 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | height x of the middle ray on the image | field (26.1, 0) | 2.45 | mm | 0.049 | printed | text, size of the image sensor (half) |
| y_edge | height y of the middle ray on the image | field (0, 20.2) | 1.84 | mm | 0.037 | printed | text, size of the image sensor (half) |

## Printed but not compared

- The curves of the aberrations in the drawings.

## Notes

- The patent prints no exact focal length. It says that the lens corresponds to 5 mm.
- "Image pickup device size" in the text is the half size: a field of 26.1 degrees and 5 mm give
  2.45 mm.
- Surfaces 6 and 12 (FFS1): the patent prints C17 = -6.7127E-05. With -6.7127E-06 the blur in the
  corners falls from 0.34 to 0.05 mm and all picture points are where they should be.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.017 mm (middle) to 0.051 mm (worst edge or corner), root mean square.
