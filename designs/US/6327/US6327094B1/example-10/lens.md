# Folded camera of two freeform prisms, 3.5 mm

- lens: US6327094B1/example-10
- source: US6327094B1
- example: Example 10, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 26.1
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
- Entrance pupil diameter 1.24.
- Fields, field angle in deg as (x, y): (0, 0), (26.1, 0), (0, 20.2), (0, -20.2), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -1 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 2.84 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | -2.84 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror, same face as the entrance |
| 10 | coordinate break |  | 2.45 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -15.44 | 0 | air | first prism, exit face |
| 13 | coordinate break |  | 0.81 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.31 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -5.26 | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 2.17 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | 0.87 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror |
| 24 | coordinate break |  | -0.87 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | second prism, exit face, same face as the first mirror |
| 27 | coordinate break |  | 2.76 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 2.0854E-02 | 3.2095E-02 | 2.0854E-02 | 3.2186E-02 | 4.8819E-02 | 3.2186E-02 |
| x^0 y^2 | 1.3433E-02 | 3.8763E-02 | 1.3433E-02 | 6.5972E-03 | 3.1471E-02 | 6.5972E-03 |
| x^2 y^1 | -1.2897E-04 | -8.6098E-04 | -1.2897E-04 | 2.2781E-03 | 1.5772E-04 | 2.2781E-03 |
| x^0 y^3 | -2.5553E-04 | -1.5903E-03 | -2.5553E-04 | 1.2993E-04 | -3.6072E-04 | 1.2993E-04 |
| x^4 y^0 | 3.6499E-05 | 1.1388E-04 | 3.6499E-05 | -1.9118E-04 | 1.2024E-04 | -1.9118E-04 |
| x^2 y^2 | -1.1309E-04 | -2.6386E-04 | -1.1309E-04 | -5.5486E-04 | -1.1655E-04 | -5.5486E-04 |
| x^0 y^4 | 4.2916E-05 | 4.6971E-04 | 4.2916E-05 | 1.5485E-05 | 4.3632E-05 | 1.5485E-05 |
| x^4 y^1 | -2.4050E-06 | -2.8541E-06 | -2.4050E-06 | -9.4440E-05 | -1.9460E-05 | -9.4440E-05 |
| x^2 y^3 | -1.9942E-05 | -8.4390E-05 | -1.9942E-05 | -7.9954E-05 | -4.5774E-07 | -7.9954E-05 |
| x^0 y^5 | -1.2349E-06 | -6.8073E-05 | -1.2349E-06 | 2.3926E-06 | -4.7119E-06 | 2.3926E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.07 | 13.48 | 0 | 0 | decenter first |
| 4 | 0 | -6.07 | -13.48 | 0 | 0 | tilts first |
| 5 | 0 | 0 | 32.48 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -32.48 | 0 | 0 | tilts first |
| 8 | 0 | 6.07 | 13.48 | 0 | 0 | decenter first |
| 10 | 0 | -6.07 | -13.48 | 0 | 0 | tilts first |
| 11 | 0 | 7.98 | -41.87 | 0 | 0 | decenter first |
| 13 | 0 | -7.98 | 41.87 | 0 | 0 | tilts first |
| 14 | 0 | 8.57 | -36.07 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -7.46 | 0 | 0 | decenter first |
| 18 | 0 | 0 | 7.46 | 0 | 0 | tilts first |
| 19 | 0 | 0.09 | -53.69 | 0 | 0 | decenter first |
| 21 | 0 | -0.09 | 53.69 | 0 | 0 | tilts first |
| 22 | 0 | -3.17 | -79.69 | 0 | 0 | decenter first |
| 24 | 0 | 3.17 | 79.69 | 0 | 0 | tilts first |
| 25 | 0 | 0.09 | -53.69 | 0 | 0 | decenter first |
| 27 | 0 | -0.09 | 53.69 | 0 | 0 | tilts first |
| 28 | 0 | -0.53 | -53.94 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | height x of the middle ray on the image | field (26.1, 0) | 1.69 | mm | 0.034 | printed | text, size of the image sensor (half) |
| y_edge | height y of the middle ray on the image | field (0, 20.2) | 1.28 | mm | 0.026 | printed | text, size of the image sensor (half) |

## Printed but not compared

- The curves of the aberrations in the drawings.

## Notes

- The patent prints no exact focal length. It says that the lens corresponds to 3.5 mm.
- "Image pickup device size" in the text is the half size: a field of 26.1 degrees and 3.5 mm give
  1.71 mm.
- Surfaces 3 and 9: the patent prints Z = 1.00. Only with Z = -1.00 the light on the axis passes the
  middle of the stop and of the picture (otherwise it misses the stop by 2 mm).
- Surfaces 20 and 26 (FFS3): the third term is printed as C6 a second time. It is C8.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.001 mm (middle) to 0.005 mm (worst edge or corner), root mean square.
