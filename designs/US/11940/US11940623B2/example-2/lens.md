# Freeform prism with two lenses for a headset, 3 elements, 16 deg to each side

- lens: US11940623B2/example-2
- source: US11940623B2
- example: numerical example 2, tables 4 to 5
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
cemented pair follows, then the cover glass of the display.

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
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12.854 | air | stop, exit pupil at the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -42.538 | 0 | 1.5709 / 33.80 | entry |
| 4 | coordinate break |  | 5.524 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | reflection |
| 7 | coordinate break |  | -5.524 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -42.538 | 0 | mirror | total reflection |
| 10 | coordinate break |  | 4.952 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | exit |
| 13 | coordinate break |  | 0.181 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 21.081 | 0.7 | 1.9591 / 17.47 |  |
| 16 | sphere | 10.516 | 5.599 | 1.5952 / 67.74 |  |
| 17 | sphere | -16.036 | 1.609 | air |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 1.1 | 1.5163 / 64.14 |  |
| 20 | sphere | infinity | 0.05 | air |  |
| 21 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 8.89520E-04 | -1.45690E-02 | 8.89520E-04 | -1.13410E-02 |
| x^0 y^2 | 1.44370E-02 | -5.65430E-03 | 1.44370E-02 | -2.28800E-03 |
| x^2 y^1 | -7.17270E-04 | -2.17680E-04 | -7.17270E-04 | -1.43290E-03 |
| x^0 y^3 | -8.03770E-05 | -1.63160E-04 | -8.03770E-05 | 1.19940E-04 |
| x^4 y^0 | -6.15450E-06 | -4.37880E-06 | -6.15450E-06 | 1.10440E-04 |
| x^2 y^2 | -1.69020E-05 | 6.14560E-06 | -1.69020E-05 | 1.34110E-04 |
| x^0 y^4 | 3.14710E-07 | 6.25730E-06 | 3.14710E-07 | 3.17380E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.528 | -1.811 | 0 | 0 | decenter first |
| 4 | 0 | -5.528 | 1.811 | 0 | 0 | tilts first |
| 5 | 0 | 0 | 22.546 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -22.546 | 0 | 0 | tilts first |
| 8 | 0 | 5.528 | -1.811 | 0 | 0 | decenter first |
| 10 | 0 | -5.528 | 1.811 | 0 | 0 | tilts first |
| 11 | 0 | 11.163 | -55.246 | 0 | 0 | decenter first |
| 13 | 0 | -11.163 | 55.246 | 0 | 0 | tilts first |
| 14 | 0 | 11.456 | -45.633 | 0 | 0 | decenter first |
| 18 | 0 | 0 | -1.107 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the y-z plane, from the image shift between two field angles close to the axis | fields (0, 0.5) and (0, -0.5), center of the pupil | 13.14 | mm | 0.1 | printed | from the last two lines of table 6 |

## Printed but not compared

- (φp/np + φn/nn)/Φ: 0.4149
- (φp/vp + φv/vn)/Φ: -0.01650
- Fans of the blur in FIG. 10, in three colors. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The fans in FIG. 10 are flat to 0.05 mm, and so are these over most of the field.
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
  this gives 13.78 mm, the same from both lines.
