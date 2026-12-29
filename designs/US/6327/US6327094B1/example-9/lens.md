# Folded camera of two freeform prisms, 4.3 mm

- lens: US6327094B1/example-9
- source: US6327094B1
- example: Example 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 32.7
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
- Entrance pupil diameter 1.54.
- Fields, field angle in deg as (x, y): (0, 0), (32.7, 0), (0, 23.2), (0, -23.2), (32.7, 23.2),
  (32.7, -23.2).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -1 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 7.68 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | -7.68 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror, same face as the entrance |
| 10 | coordinate break |  | 3.72 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | -17.23 | 0 | air | first prism, exit face |
| 13 | coordinate break |  | 1.64 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.03 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | even asphere | -22.15 | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 2.8 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | 1.5 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror |
| 24 | coordinate break |  | -1.5 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | second prism, exit face, same face as the first mirror |
| 27 | coordinate break |  | 3.65 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.5487E-04 | -2.7860E-05 | 2.7817E-06 | -1.1756E-07 |
| 17 | 0 | 3.4739E-04 | 3.4155E-04 | -1.4546E-04 | 2.5281E-05 |

| term | surface 3 | surface 6 | surface 9 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.3513E-02 | 2.3647E-02 | 1.3513E-02 | 3.1409E-02 | 3.7698E-02 | 3.1409E-02 |
| x^0 y^2 | 8.1119E-03 | 2.4838E-02 | 8.1119E-03 | 8.2449E-03 | 2.6462E-02 | 8.2449E-03 |
| x^2 y^1 | -2.7322E-04 | -4.3719E-04 | -2.7322E-04 | -5.6692E-04 | 3.5685E-04 | -5.6692E-04 |
| x^0 y^3 | -7.9931E-05 | -1.2569E-04 | -7.9931E-05 | 2.5394E-04 | 4.7497E-04 | 2.5394E-04 |
| x^4 y^0 | -1.9854E-05 | -8.0404E-05 | -1.9854E-05 | 4.4424E-05 | 6.2480E-05 | 4.4424E-05 |
| x^2 y^2 | 6.0903E-06 | -4.8855E-05 | 6.0903E-06 | -1.3224E-04 | 1.0356E-05 | -1.3224E-04 |
| x^0 y^4 | 1.3697E-05 | 1.5049E-04 | 1.3697E-05 | 4.9210E-05 | 8.1350E-05 | 4.9210E-05 |
| x^4 y^1 | 7.9589E-06 | 1.2694E-05 | 7.9589E-06 | 2.0438E-05 | 9.5814E-06 | 2.0438E-05 |
| x^2 y^3 | -1.3932E-06 | -1.1625E-05 | -1.3932E-06 | 7.1847E-06 | 5.5444E-06 | 7.1847E-06 |
| x^0 y^5 | 2.5333E-07 | 3.8112E-06 | 2.5333E-07 | -4.2376E-06 | 5.5879E-06 | -4.2376E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.13 | -15.05 | 0 | 0 | decenter first |
| 4 | 0 | -6.13 | 15.05 | 0 | 0 | tilts first |
| 5 | 0 | 0.75 | 13.71 | 0 | 0 | decenter first |
| 7 | 0 | -0.75 | -13.71 | 0 | 0 | tilts first |
| 8 | 0 | 6.13 | -15.05 | 0 | 0 | decenter first |
| 10 | 0 | -6.13 | 15.05 | 0 | 0 | tilts first |
| 11 | 0 | 14.13 | -71.33 | 0 | 0 | decenter first |
| 13 | 0 | -14.13 | 71.33 | 0 | 0 | tilts first |
| 14 | 0 | 17.22 | -62 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -0.04 | 0 | 0 | decenter first |
| 18 | 0 | 0 | 0.04 | 0 | 0 | tilts first |
| 19 | 0 | 0 | 53.61 | 0 | 0 | decenter first |
| 21 | 0 | 0 | -53.61 | 0 | 0 | tilts first |
| 22 | 0 | 4.83 | 83.95 | 0 | 0 | decenter first |
| 24 | 0 | -4.83 | -83.95 | 0 | 0 | tilts first |
| 25 | 0 | 0 | 53.61 | 0 | 0 | decenter first |
| 27 | 0 | 0 | -53.61 | 0 | 0 | tilts first |
| 28 | 0 | 0.92 | 62 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | height x of the middle ray on the image | field (32.7, 0) | 2.45 | mm | 0.049 | printed | text, size of the image sensor (half) |
| y_edge | height y of the middle ray on the image | field (0, 23.2) | 1.84 | mm | 0.037 | printed | text, size of the image sensor (half) |

## Printed but not compared

- The curves of the aberrations in the drawings.

## Notes

- The patent prints no exact focal length. It says that the lens corresponds to 4.3 mm.
- "Image pickup device size" in the text is the half size: a field of 32.7 degrees and 4.3 mm give
  2.76 mm.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.002 mm (middle) to 0.005 mm (worst edge or corner), root mean square.
