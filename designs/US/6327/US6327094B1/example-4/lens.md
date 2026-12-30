# Folded camera of two freeform prisms, 5 mm

- lens: US6327094B1/example-4
- source: US6327094B1
- example: Example 4, in text.md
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
| 1 | sphere | infinity | 0.24 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 83.89 | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 5.68 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | 1.7 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror |
| 10 | coordinate break |  | -1.7 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | first prism, exit face, same face as the first mirror |
| 13 | coordinate break |  | 2.76 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.22 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | 9.75 | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 2.71 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | 1.69 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror |
| 24 | coordinate break |  | -1.69 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | second prism, exit face, same face as the first mirror |
| 27 | coordinate break |  | 3.21 |  |  |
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
| x^2 y^0 | -6.3358E-03 | -2.3637E-02 | -6.3358E-03 | 2.6075E-02 | 3.6244E-02 | 2.6075E-02 |
| x^0 y^2 | -1.5557E-03 | -1.8511E-02 | -1.5557E-03 | 7.0386E-03 | 2.8169E-02 | 7.0386E-03 |
| x^2 y^1 | 6.6937E-04 | 1.5064E-03 | 6.6937E-04 | 1.7598E-03 | 5.9800E-04 | 1.7598E-03 |
| x^0 y^3 | 6.2158E-06 | -1.8602E-05 | 6.2158E-06 | -1.6042E-04 | -1.8425E-04 | -1.6042E-04 |
| x^4 y^0 | 1.6612E-04 | 2.1894E-04 | 1.6612E-04 | 2.8095E-04 | 1.1767E-04 | 2.8095E-04 |
| x^2 y^2 | 6.4652E-05 | 1.0786E-03 | 6.4652E-05 | -6.0469E-04 | -2.0855E-04 | -6.0469E-04 |
| x^0 y^4 | 1.7089E-05 | 2.4116E-04 | 1.7089E-05 | 4.2855E-05 | 6.6760E-05 | 4.2855E-05 |
| x^4 y^1 | 2.6595E-05 | 7.9889E-05 | 2.6595E-05 | -6.6903E-05 | -2.3652E-05 | -6.6903E-05 |
| x^2 y^3 | -3.5633E-06 | 2.5396E-04 | -3.5633E-06 | -7.2733E-05 | 1.7128E-05 | -7.2733E-05 |
| x^0 y^5 | 1.3013E-06 | -1.2496E-05 | 1.3013E-06 | 2.7031E-06 | -8.0804E-06 | 2.7031E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 25.89 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -25.89 | 0 | 0 | tilts first |
| 5 | 0 | -0.89 | 66.31 | 0 | 0 | decenter first |
| 7 | 0 | 0.89 | -66.31 | 0 | 0 | tilts first |
| 8 | 0 | 1.66 | 96.36 | 0 | 0 | decenter first |
| 10 | 0 | -1.66 | -96.36 | 0 | 0 | tilts first |
| 11 | 0 | -0.89 | 66.31 | 0 | 0 | decenter first |
| 13 | 0 | 0.89 | -66.31 | 0 | 0 | tilts first |
| 14 | 0 | -1.18 | 70.46 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -15.65 | 0 | 0 | decenter first |
| 18 | 0 | 0 | 15.65 | 0 | 0 | tilts first |
| 19 | 0 | 0.25 | -58.86 | 0 | 0 | decenter first |
| 21 | 0 | -0.25 | 58.86 | 0 | 0 | tilts first |
| 22 | 0 | -3.83 | -90.24 | 0 | 0 | decenter first |
| 24 | 0 | 3.83 | 90.24 | 0 | 0 | tilts first |
| 25 | 0 | 0.25 | -58.86 | 0 | 0 | decenter first |
| 27 | 0 | -0.25 | 58.86 | 0 | 0 | tilts first |
| 28 | 0 | 0.14 | -71.07 | 0 | 0 | decenter first |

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
- Surface 9 (FFS2): the patent prints C4 and C6 without a minus sign. Only with it (C4 =
  -2.3637E-02, C6 = -1.8511E-02) the picture has the printed size and is sharp. The text also gives
  this mirror a negative power.
- Surfaces 20 and 26 (FFS3): the patent prints C8 = 1.7598E-04. With 1.7598E-03 the blur at the edge
  of the picture falls from 0.12 to 0.02 mm and the picture has no more shear.
- Surfaces 20 and 26: the patent calls one term C16, a power that a symmetric surface cannot have.
  It is C15.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.012 mm (middle) to 0.033 mm (worst edge or corner), root mean square.
