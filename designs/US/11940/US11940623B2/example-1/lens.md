# Freeform prism with two lenses for a headset, 3 elements, 16 deg to each side

- lens: US11940623B2/example-1
- source: US11940623B2
- example: numerical example 1, tables 1 to 2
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
negative and a positive lens follow, then the cover glass of the display.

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
| 1 | sphere | infinity | 12.854 | air | stop, exit pupil at the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -42.539 | 0 | 1.5709 / 33.80 | entry |
| 4 | coordinate break |  | 5.524 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | reflection |
| 7 | coordinate break |  | -5.524 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -42.539 | 0 | mirror | total reflection |
| 10 | coordinate break |  | 4.944 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | exit |
| 13 | coordinate break |  | 0.197 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 21.081 | 0.7 | 1.9591 / 17.47 |  |
| 16 | sphere | 11.480 | 0.303 | air |  |
| 17 | sphere | 12.000 | 5.599 | 1.5378 / 74.70 |  |
| 18 | sphere | -16.036 | 1.777 | air |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 1.1 | 1.5163 / 64.14 |  |
| 21 | sphere | infinity | 0.05 | air |  |
| 22 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.01250E-03 | -1.44450E-02 | 1.01250E-03 | -9.75750E-03 |
| x^0 y^2 | 1.43310E-02 | -5.44430E-03 | 1.43310E-02 | -4.50810E-03 |
| x^2 y^1 | -6.48360E-04 | -1.93510E-04 | -6.48360E-04 | -1.18910E-03 |
| x^0 y^3 | -7.77060E-05 | -1.54480E-04 | -7.77060E-05 | 1.27510E-04 |
| x^4 y^0 | -4.70750E-06 | -4.26190E-06 | -4.70750E-06 | 9.26130E-05 |
| x^2 y^2 | -1.41390E-05 | 5.20380E-06 | -1.41390E-05 | 1.12430E-04 |
| x^0 y^4 | 5.08590E-07 | 6.22060E-06 | 5.08590E-07 | 2.03120E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.540 | -1.809 | 0 | 0 | decenter first |
| 4 | 0 | -5.540 | 1.809 | 0 | 0 | tilts first |
| 5 | 0 | 0 | 22.540 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -22.540 | 0 | 0 | tilts first |
| 8 | 0 | 5.540 | -1.809 | 0 | 0 | decenter first |
| 10 | 0 | -5.540 | 1.809 | 0 | 0 | tilts first |
| 11 | 0 | 11.167 | -55.227 | 0 | 0 | decenter first |
| 13 | 0 | -11.167 | 55.227 | 0 | 0 | tilts first |
| 14 | 0 | 11.450 | -45.618 | 0 | 0 | decenter first |
| 19 | 0 | 0 | -1.158 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the y-z plane, from the image shift between two field angles close to the axis | fields (0, 0.5) and (0, -0.5), center of the pupil | 13.78 | mm | 0.1 | printed | from the last two lines of table 3 |

## Printed but not compared

- (φp/np + φn/nn)/Φ: 0.3950
- (φp/vp + φv/vn)/Φ: -0.01550
- Fans of the blur in FIG. 9, in three colors. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The fans in FIG. 9 are flat to 0.05 mm, and so are these over most of the field.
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
  this gives [(0, 0), (0, 5), (0, -5), (0, 10), (0, -10), (10, 0), (15, 0), (15, 8)] mm, the same
  from both lines.
