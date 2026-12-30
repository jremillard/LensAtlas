# Folded camera of two freeform prisms, 5 mm

- lens: US6084715A/example-1
- source: US6084715A
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat camera lens for electronic cameras and endoscopes, by Olympus. It has no ordinary lens:
two plastic prisms with curved, freeform faces fold the light and form the picture. One face of each
prism works twice, once as a window and once as a mirror by total reflection. The stop and a filter
lie between the prisms.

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
- Stop: surface 17.
- Entrance pupil diameter 1.78.
- Fields, field angle in deg as (x, y): (0, 0), (26.1, 0), (0, 20.2), (0, -20.2), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 5.12 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | -5.12 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror, same face as the entrance |
| 10 | coordinate break |  | 3.37 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | -9.69 | 0 | air | first prism, exit face |
| 13 | coordinate break |  | -1.4 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1 | 1.4924 / 57.6 | low-pass filter |
| 16 | sphere | infinity | 0.5 | air | low-pass filter |
| 17 | sphere | infinity | 1.18 | air | stop, reference plane 2 |
| 18 | coordinate break |  | 0 |  |  |
| 19 | even asphere | 241.31 | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 20 | coordinate break |  | 2.73 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 23 | coordinate break |  | 1.4 |  |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 0 | mirror | second prism, second mirror |
| 26 | coordinate break |  | -1.4 |  |  |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 0 | air | second prism, exit face, same face as the first mirror |
| 29 | coordinate break |  | 2.9 |  |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.7365E-04 | -6.2259E-06 | 9.9952E-08 | -6.7329E-10 |
| 19 | 0 | -5.8239E-04 | 1.3867E-04 | -9.4417E-06 | 2.5524E-07 |

| term | surface 3 | surface 6 | surface 9 | surface 22 | surface 25 | surface 28 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 7.9105E-03 | 1.1670E-02 | 7.9105E-03 | 1.4319E-02 | 3.4614E-02 | 1.4319E-02 |
| x^0 y^2 | 5.8456E-03 | 1.5926E-02 | 5.8456E-03 | 6.6299E-03 | 2.9441E-02 | 6.6299E-03 |
| x^2 y^1 | -8.2836E-06 | -6.3243E-05 | -8.2836E-06 | -8.7012E-05 | 2.6927E-04 | -8.7012E-05 |
| x^0 y^3 | -1.7361E-04 | -8.1559E-04 | -1.7361E-04 | 3.5430E-04 | 6.4034E-04 | 3.5430E-04 |
| x^4 y^0 | -2.5521E-06 | 3.2830E-06 | -2.5521E-06 | 2.2861E-05 | 4.4102E-05 | 2.2861E-05 |
| x^2 y^2 | -2.2102E-05 | -2.6658E-05 | -2.2102E-05 | 4.0481E-05 | 9.9462E-06 | 4.0481E-05 |
| x^0 y^4 | 1.3676E-05 | 1.6086E-04 | 1.3676E-05 | 1.1692E-04 | 2.5689E-04 | 1.1692E-04 |
| x^4 y^1 | 4.7297E-06 | 6.2610E-06 | 4.7297E-06 | 2.3745E-05 | 8.8311E-06 | 2.3745E-05 |
| x^2 y^3 | -5.5491E-07 | 6.8933E-07 | -5.5491E-07 | -2.3469E-05 | -1.6809E-07 | -2.3469E-05 |
| x^0 y^5 | -1.0642E-06 | -1.4004E-05 | -1.0642E-06 | -7.4046E-06 | 2.1963E-05 | -7.4046E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.75 | -23.9 | 0 | 0 | decenter first |
| 4 | 0 | -3.75 | 23.9 | 0 | 0 | tilts first |
| 5 | 0 | 0.56 | 11.23 | 0 | 0 | decenter first |
| 7 | 0 | -0.56 | -11.23 | 0 | 0 | tilts first |
| 8 | 0 | 3.75 | -23.9 | 0 | 0 | decenter first |
| 10 | 0 | -3.75 | 23.9 | 0 | 0 | tilts first |
| 11 | 0 | 10.1 | -77.63 | 0 | 0 | decenter first |
| 13 | 0 | -10.1 | 77.63 | 0 | 0 | tilts first |
| 14 | 0 | 13.24 | -74.91 | 0 | 0 | decenter first |
| 18 | 0 | -1.92 | -4.42 | 0 | 0 | decenter first |
| 20 | 0 | 1.92 | 4.42 | 0 | 0 | tilts first |
| 21 | 0 | 0.07 | 53.98 | 0 | 0 | decenter first |
| 23 | 0 | -0.07 | -53.98 | 0 | 0 | tilts first |
| 24 | 0 | 4.09 | 89.11 | 0 | 0 | decenter first |
| 26 | 0 | -4.09 | -89.11 | 0 | 0 | tilts first |
| 27 | 0 | 0.07 | 53.98 | 0 | 0 | decenter first |
| 29 | 0 | -0.07 | -53.98 | 0 | 0 | tilts first |
| 30 | 0 | -0.42 | 74.91 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | height x of the middle ray on the image | field (26.1, 0) | 2.45 | mm | 0.049 | printed | text, size of the image sensor (half) |
| y_edge | height y of the middle ray on the image | field (0, 20.2) | 1.84 | mm | 0.037 | printed | text, size of the image sensor (half) |
| i3 | angle of incidence of the middle ray on surface 6 | field (0, 0) | 20.713 | deg | 0.1 | printed | text after Example 1, surface No. 3 |
| i4 | angle of incidence of the middle ray on surface 9 | field (0, 0) | 55.849 | deg | 0.1 | printed | text after Example 1, surface No. 4 |
| i10 | angle of incidence of the middle ray on surface 22 | field (0, 0) | 55.311 | deg | 0.1 | printed | text after Example 1, surface No. 10 |
| i11 | angle of incidence of the middle ray on surface 25 | field (0, 0) | 20.183 | deg | 0.1 | printed | text after Example 1, surface No. 11 |

## Printed but not compared

- The curves of the aberrations in the drawings.

## Notes

- The patent prints no exact focal length. It says that the lens corresponds to 5 mm.
- "Image pickup device size" in the text is the half size: a field of 26.1 degrees and 5 mm give
  2.45 mm.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.002 mm (middle) to 0.006 mm (worst edge or corner), root mean square.
