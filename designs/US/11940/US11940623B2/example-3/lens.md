# Freeform prism with two lenses for a headset, 3 elements, 16 deg to each side

- lens: US11940623B2/example-3
- source: US11940623B2
- example: numerical example 3, tables 7 to 8
- type: headset eyepiece
- elements: 3
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 18.2
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a headset display, by Canon, from the patent "Observation optical system and display
apparatus". Traced from the eye to the display, the light enters a wedge-shaped prism, is reflected
at its rear face, is totally reflected at its front face, and leaves through the third face. A
cemented pair follows, positive lens first, then the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 1, diameter 8.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.16), (0, -9.16), (16, 0), (16, 9.16), (16,
  -9.16).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 13.128 | air | stop, exit pupil at the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -39.773 | 0 | 1.5709 / 33.80 | entry |
| 4 | coordinate break |  | 5.824 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | reflection |
| 7 | coordinate break |  | -5.824 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -39.773 | 0 | mirror | total reflection |
| 10 | coordinate break |  | 4.528 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | exit |
| 13 | coordinate break |  | 0.158 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 14.142 | 6.667 | 1.5378 / 74.70 |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -13.332 | 0.7 | 1.9591 / 17.47 |  |
| 18 | sphere | -20.076 | 3.123 | air |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 1.1 | 1.5163 / 64.14 |  |
| 21 | sphere | infinity | 0.05 | air |  |
| 22 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.15590E-03 | -1.35580E-02 | 1.15590E-03 | 6.10840E-03 |
| x^0 y^2 | 1.30800E-02 | -6.24750E-03 | 1.30800E-02 | 1.23740E-02 |
| x^2 y^1 | -5.27980E-04 | -1.42130E-04 | -5.27980E-04 | -9.99100E-04 |
| x^0 y^3 | -8.35340E-05 | -1.10180E-04 | -8.35340E-05 | -3.18400E-04 |
| x^4 y^0 | -1.60490E-06 | -3.31930E-06 | -1.60490E-06 | -6.87750E-06 |
| x^2 y^2 | -8.38120E-06 | 1.86870E-06 | -8.38120E-06 | -6.12390E-05 |
| x^0 y^4 | 9.61100E-07 | 3.25970E-06 | 9.61100E-07 | -2.44490E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.838 | -1.928 | 0 | 0 | decenter first |
| 4 | 0 | -5.838 | 1.928 | 0 | 0 | tilts first |
| 5 | 0 | 0 | 22.534 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -22.534 | 0 | 0 | tilts first |
| 8 | 0 | 5.838 | -1.928 | 0 | 0 | decenter first |
| 10 | 0 | -5.838 | 1.928 | 0 | 0 | tilts first |
| 11 | 0 | 11.032 | -55.219 | 0 | 0 | decenter first |
| 13 | 0 | -11.032 | 55.219 | 0 | 0 | tilts first |
| 14 | 0 | 11.26 | -51.377 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -1.156 | 0 | 0 | decenter first |
| 19 | 0 | 0 | -1.158 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the y-z plane, from the image shift between two field angles close to the axis | fields (0, 0.5) and (0, -0.5), center of the pupil | 15.01 | mm | 0.1 | printed | from the last two lines of table 9 |

## Printed but not compared

- (φp/np + φn/nn)/Φ: 0.5242
- (φp/vp + φv/vn)/Φ: -0.0053
- Fans of the blur in FIG. 11, in three colors. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The fans in FIG. 11 are flat to 0.05 mm, and so are these over most of the field.
- The patent gives most surfaces by y, z and a turn around x in the axes of its first surface,
  counterclockwise as positive with z to the right and y up. So the signs of the tilts are reversed
  here. Each such surface stands between two coordinate breaks, and the second one undoes the first.
  Tilts of the lenses and of the cover glass stay in force for the surfaces after them.
- The light meets the front face of the prism twice, so it is in the table twice, as surface 3 and
  surface 9.
- The patent does not print the size of the pupil. In FIG. 4 the rays in the pupil are 8 mm apart,
  so 8 mm is used.
- The patent does not print the focal length, but it prints the powers of the lenses divided by
  glass numbers and by the power of the whole system. With the powers of the lenses from the table
  this gives 15.01 mm, the same from both lines.
- The printed tilt of 1.156 deg in the row of S7, the cemented face, is doubtful. With the printed
  value the upper field is blurred up to 0.13 mm at the edge of the pupil, but FIG. 11 is flat
  there. With -2.03 deg, counted as in the patent, it is sharp. With 0 or with the opposite sign it
  is better than as printed. It is kept as printed. The focal length comes out as 15.65 mm instead
  of 15.01, so something else in this table is wrong too.
- So the expected value `f` is doubtful.
