# Folded camera of two freeform prisms, 5 mm

- lens: US6327094B1/example-6
- source: US6327094B1
- example: Example 6, in text.md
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
| 1 | sphere | infinity | -0.91 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 6.27 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | -6.27 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror, same face as the entrance |
| 10 | coordinate break |  | 2.74 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -43.81 | 0 | air | first prism, exit face |
| 13 | coordinate break |  | 1.71 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.02 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 3.36 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | -3.36 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror, same face as the entrance |
| 24 | coordinate break |  | 0.98 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | 6.64 | 0 | air | second prism, exit face |
| 27 | coordinate break |  | 0.44 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.4406E-02 | 3.6310E-02 | 1.4406E-02 | -1.0586E-02 | -2.7505E-02 | -1.0586E-02 |
| x^0 y^2 | 6.2753E-03 | 3.1671E-02 | 6.2753E-03 | -7.2769E-04 | -2.0471E-02 | -7.2769E-04 |
| x^2 y^1 | -2.2691E-05 | 8.6034E-04 | -2.2691E-05 | 1.5849E-03 | 5.5810E-04 | 1.5849E-03 |
| x^0 y^3 | -2.9838E-04 | -1.2966E-03 | -2.9838E-04 | -1.7212E-05 | 9.1509E-05 | -1.7212E-05 |
| x^4 y^0 | -1.0722E-05 | 1.1208E-04 | -1.0722E-05 | 2.2782E-05 | -1.1389E-05 | 2.2782E-05 |
| x^2 y^2 | -1.0493E-04 | -3.8279E-04 | -1.0493E-04 | -4.2389E-04 | -1.8475E-04 | -4.2389E-04 |
| x^0 y^4 | 2.0358E-06 | 8.1242E-05 | 2.0358E-06 | -1.9404E-05 | -3.6730E-05 | -1.9404E-05 |
| x^4 y^1 | 5.2767E-06 | 3.0459E-05 | 5.2767E-06 | 3.7578E-06 | 3.8568E-06 | 3.7578E-06 |
| x^2 y^3 | -1.5960E-06 | -4.7616E-06 | -1.5960E-06 | 2.0147E-05 | -1.8287E-05 | 2.0147E-05 |
| x^0 y^5 | -7.3131E-07 | -1.8571E-05 | -7.3131E-07 | 9.3400E-07 | -2.7640E-06 | 9.3400E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.19 | -14.69 | 0 | 0 | decenter first |
| 4 | 0 | -5.19 | 14.69 | 0 | 0 | tilts first |
| 5 | 0 | 0.57 | 14.73 | 0 | 0 | decenter first |
| 7 | 0 | -0.57 | -14.73 | 0 | 0 | tilts first |
| 8 | 0 | 5.19 | -14.69 | 0 | 0 | decenter first |
| 10 | 0 | -5.19 | 14.69 | 0 | 0 | tilts first |
| 11 | 0 | 11.31 | -57.37 | 0 | 0 | decenter first |
| 13 | 0 | -11.31 | 57.37 | 0 | 0 | tilts first |
| 14 | 0 | 16.01 | -70.02 | 0 | 0 | decenter first |
| 16 | 0 | -2.27 | 19.83 | 0 | 0 | decenter first |
| 18 | 0 | 2.27 | -19.83 | 0 | 0 | tilts first |
| 19 | 0 | -0.29 | -11.9 | 0 | 0 | decenter first |
| 21 | 0 | 0.29 | 11.9 | 0 | 0 | tilts first |
| 22 | 0 | -2.27 | 19.83 | 0 | 0 | decenter first |
| 24 | 0 | 2.27 | -19.83 | 0 | 0 | tilts first |
| 25 | 0 | -4.94 | 70.13 | 0 | 0 | decenter first |
| 27 | 0 | 4.94 | -70.13 | 0 | 0 | tilts first |
| 28 | 0 | -6.17 | 70.02 | 0 | 0 | decenter first |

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
- Surfaces 6 and 9: the patent prints FFS1 and FFS2 the wrong way round, as in Example 5.
- C15 of FFS1 (8.1242E-05) and of FFS2 (2.0358E-06) are swapped in the patent. With the printed
  order the upper edge of the picture is 1.3 mm off and blurred by 0.9 mm; swapped it is right.
- Surface 23: the place is printed "(75". It is (5).
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.010 mm (middle) to 0.023 mm (worst edge or corner), root mean square.
