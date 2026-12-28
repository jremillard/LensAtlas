# Freeform prism with 3 lenses behind a light guide, for a headset, 20 deg to each side

- lens: US11940623B2/example-5
- source: US11940623B2
- example: numerical example 5, tables 13 to 14
- type: headset eyepiece
- elements: 4
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a headset display, by Canon, from the patent "Observation optical system and display
apparatus". Traced from the eye to the display, the light enters a wedge-shaped prism, is reflected
at its rear face, is totally reflected at its front face, and leaves through the third face. A
cemented pair and one more positive lens follow. In front of the prism is a light guide with the
exit pupil on a tilted plane inside it. In the product the light runs a long way in the guide,
folded by total reflection. The patent gives it unfolded.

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y, in air before
  the light guide.

## System

- Object at infinity.
- Stop: surface 3, diameter 8.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.6), (0, -11.6), (20, 0), (20, 11.6), (20,
  -11.6).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | 1.5163 / 64.14 | light guide |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 0 | 1.5163 / 64.14 | stop, exit pupil in the light guide |
| 4 | coordinate break |  | 16.3 |  |  |
| 5 | sphere | infinity | 0.436 | air | end of the light guide |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0 | 1.5709 / 33.8 | entry |
| 8 | coordinate break |  | 5.955 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0 | mirror | reflection |
| 11 | coordinate break |  | -5.955 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 0 | mirror | total reflection |
| 14 | coordinate break |  | 4.657 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | air | exit |
| 17 | coordinate break |  | -0.049 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | 20.571 | 0.6 | 1.9861 / 16.48 |  |
| 20 | sphere | 9.1362 | 5 | 1.8061 / 40.93 |  |
| 21 | sphere | 65.745 | 0.2 | air |  |
| 22 | sphere | 21.576 | 2.5 | 1.4388 / 94.66 |  |
| 23 | sphere | -182.14 | 1 | air |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | 0.7 | 1.5163 / 64.14 |  |
| 26 | sphere | infinity | 0.07 | air |  |
| 27 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| term | surface 7 | surface 10 | surface 13 | surface 16 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^1 |  | 4.28400E-03 |  |  |
| x^2 y^0 | -8.36160E-03 | -1.25360E-02 | -8.36160E-03 | -2.25760E-02 |
| x^0 y^2 | 1.35180E-03 | -6.97650E-03 | 1.35180E-03 | 8.97110E-03 |
| x^2 y^1 | -5.25880E-04 | -1.82440E-04 | -5.25880E-04 | -2.39400E-04 |
| x^0 y^3 | -9.30450E-05 | -1.44440E-04 | -9.30450E-05 | 2.37510E-04 |
| x^4 y^0 | -1.31050E-05 | -3.35500E-06 | -1.31050E-05 | 1.09240E-05 |
| x^2 y^2 | -2.45590E-05 | 2.63190E-07 | -2.45590E-05 | -1.29670E-04 |
| x^0 y^4 | -4.13130E-07 | 3.60360E-06 | -4.13130E-07 | 2.95150E-05 |
| x^4 y^1 | 1.97830E-06 | 1.21150E-06 | 1.97830E-06 | 5.55250E-06 |
| x^2 y^3 | -8.40540E-07 | 1.77710E-07 | -8.40540E-07 | -9.51400E-06 |
| x^0 y^5 | 1.44420E-10 | -3.60630E-07 | 1.44420E-10 | 9.90690E-06 |
| x^6 y^0 | 4.86530E-09 | -1.31560E-07 | 4.86530E-09 | 5.69480E-08 |
| x^4 y^2 | -1.20490E-07 | -3.13570E-07 | -1.20490E-07 | 1.31780E-06 |
| x^2 y^4 | -1.63390E-08 | -5.22560E-08 | -1.63390E-08 | 3.39170E-07 |
| x^0 y^6 | -9.29670E-09 | -2.41770E-08 | -9.29670E-09 | -2.62970E-07 |
| x^6 y^1 |  | -6.35560E-09 |  |  |
| x^4 y^3 |  | 1.36560E-09 |  |  |
| x^2 y^5 |  | -6.63870E-09 |  |  |
| x^0 y^7 |  | 3.65470E-09 |  |  |
| x^8 y^0 |  | 2.31380E-09 |  |  |
| x^6 y^2 |  | 1.67480E-09 |  |  |
| x^4 y^4 |  | 2.59310E-09 |  |  |
| x^2 y^6 |  | 9.76190E-10 |  |  |
| x^0 y^8 |  | -1.45360E-11 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 23 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -23 | 0 | 0 | tilts first |
| 6 | 0 | 6.2725 | -1.1839 | 0 | 0 | decenter first |
| 8 | 0 | -6.2725 | 1.1839 | 0 | 0 | tilts first |
| 9 | 0 | 0 | 23.244 | 0 | 0 | decenter first |
| 11 | 0 | 0 | -23.244 | 0 | 0 | tilts first |
| 12 | 0 | 6.2725 | -1.1839 | 0 | 0 | decenter first |
| 14 | 0 | -6.2725 | 1.1839 | 0 | 0 | tilts first |
| 15 | 0 | 11.603 | -53.426 | 0 | 0 | decenter first |
| 17 | 0 | -11.603 | 53.426 | 0 | 0 | tilts first |
| 18 | 0 | 12.233 | -44.920 | 0 | 0 | decenter first |
| 24 | 0 | 0 | 1.0927 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the y-z plane, from the image shift between two field angles close to the axis | fields (0, 0.5) and (0, -0.5), center of the pupil | 14.61 | mm | 0.1 | printed | from the last two lines of table 15 |

## Printed but not compared

- (φp/np + φn/nn)/Φ: 0.4396
- (φp/vp + φn/vn)/Φ: -0.02010
- Fans of the blur in FIG. 13, in three colors. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The fans in FIG. 13 are flat to 0.05 mm, and so are these over most of the field.
- The patent gives most surfaces by y, z and a turn around x in the axes of its first surface,
  counterclockwise as positive with z to the right and y up. So the signs of the tilts are reversed
  here. Each such surface stands between two coordinate breaks, and the second one undoes the first.
  Tilts of the lenses and of the cover glass stay in force for the surfaces after them.
- The light meets the front face of the prism twice, so it is in the table twice, as surface 7 and
  surface 13.
- The patent does not print the size of the pupil. In FIG. 7 the rays on the tilted stop reach about
  4 mm from the axis along the surface, so 8 mm is used.
- The patent does not print the focal length, but it prints the powers of the lenses divided by
  glass numbers and by the power of the whole system. With the powers of the lenses from the table
  this gives 15.01 mm, the same from both lines.
- Up to about 12 deg to the side the picture is sharp. At 20 deg, rays through the outer quarter of
  the pupil land up to 2 mm away, while FIG. 12 and 13 are flat. Every coefficient was checked on
  the page. Perhaps the patent leaves out terms of order 7 and 8 of the front face, which it does
  give for the rear mirror.
- The patent prints the shape FFS2 for S6. S6 is the same face as S4, with the same place, so FFS1
  is used, as in example 4. With FFS2 there is no picture.
- The picture is out of focus by about 0.35 mm, over the whole field. Probably one distance is
  misprinted. The printed powers of the lenses agree with their radii, thicknesses and glasses, so
  it is a distance. With 0.65 instead of 1 after S12, or 2.0 instead of 2.5 after S11, the picture
  is sharp and the focal length is 14.6 as printed, instead of 14.38. The page does not tell which
  one it is, so the numbers are kept as printed.
- So the expected value `f` is doubtful.
