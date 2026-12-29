# Folded camera of two freeform prisms, 5 mm

- lens: US6327094B1/example-7
- source: US6327094B1
- example: Example 7, in text.md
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
- Entrance pupil diameter 1.78.
- Fields, field angle in deg as (x, y): (0, 0), (26.1, 0), (0, 20.2), (0, -20.2), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.14 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -18 | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 4.69 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | 1.93 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror |
| 10 | coordinate break |  | -1.93 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | first prism, exit face, same face as the first mirror |
| 13 | coordinate break |  | 6.58 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.83 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 1.96 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | -1.96 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror, same face as the entrance |
| 24 | coordinate break |  | 3.09 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | -7.53 | 0 | air | second prism, exit face |
| 27 | coordinate break |  | 0.78 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -8.0690E-03 | -1.9233E-02 | -8.0690E-03 | -6.6799E-03 | -1.9936E-02 | -6.6799E-03 |
| x^0 y^2 | 1.0994E-02 | 1.3289E-02 | 1.0994E-02 | 3.6521E-03 | -4.4471E-03 | 3.6521E-03 |
| x^2 y^1 | -1.1605E-03 | -3.3501E-03 | -1.1605E-03 | 1.6716E-03 | 2.6589E-03 | 1.6716E-03 |
| x^0 y^3 | 1.0408E-04 | 5.2058E-05 | 1.0408E-04 | -1.0088E-04 | 2.4845E-04 | -1.0088E-04 |
| x^4 y^0 | 1.1135E-04 | 3.2245E-04 | 1.1135E-04 | -2.2729E-04 | -1.3765E-04 | -2.2729E-04 |
| x^2 y^2 | -3.7395E-04 | -8.7661E-04 | -3.7395E-04 | 7.0411E-05 | 1.0999E-03 | 7.0411E-05 |
| x^0 y^4 | -2.4881E-05 | -4.1891E-06 | -2.4881E-05 | -2.9328E-05 | 4.1789E-05 | -2.9328E-05 |
| x^4 y^1 | 6.1074E-05 | 2.0917E-04 | 6.1074E-05 | -2.7090E-04 | -3.1322E-04 | -2.7090E-04 |
| x^2 y^3 | -4.2711E-05 | -6.0632E-05 | -4.2711E-05 | 1.9903E-04 | 6.2298E-04 | 1.9903E-04 |
| x^0 y^5 | -1.0346E-06 | 4.5070E-06 | -1.0346E-06 | 5.6974E-06 | 5.1149E-05 | 5.6974E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 7.73 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -7.73 | 0 | 0 | tilts first |
| 5 | 0 | -0.21 | 56.11 | 0 | 0 | decenter first |
| 7 | 0 | 0.21 | -56.11 | 0 | 0 | tilts first |
| 8 | 0 | 5.21 | 80.86 | 0 | 0 | decenter first |
| 10 | 0 | -5.21 | -80.86 | 0 | 0 | tilts first |
| 11 | 0 | -0.21 | 56.11 | 0 | 0 | decenter first |
| 13 | 0 | 0.21 | -56.11 | 0 | 0 | tilts first |
| 14 | 0 | -0.26 | 47.19 | 0 | 0 | decenter first |
| 16 | 0 | -3.36 | -10.85 | 0 | 0 | decenter first |
| 18 | 0 | 3.36 | 10.85 | 0 | 0 | tilts first |
| 19 | 0 | 0.15 | -31.98 | 0 | 0 | decenter first |
| 21 | 0 | -0.15 | 31.98 | 0 | 0 | tilts first |
| 22 | 0 | -3.36 | -10.85 | 0 | 0 | decenter first |
| 24 | 0 | 3.36 | 10.85 | 0 | 0 | tilts first |
| 25 | 0 | -5.87 | 33.38 | 0 | 0 | decenter first |
| 27 | 0 | 5.87 | -33.38 | 0 | 0 | tilts first |
| 28 | 0 | -6.57 | 41.83 | 0 | 0 | decenter first |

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
- The blur grows to about 0.1 mm at the edge of the picture, more than in the other examples. A
  search of all single misprints found nothing better, so the table is kept as printed.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.037 mm (middle) to 0.131 mm (worst edge or corner), root mean square.
