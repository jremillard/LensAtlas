# Folded zoom lens with 4 freeform mirrors, 1.9x, 54 to 29 deg

- lens: US6522475B2/example-8
- source: US6522475B2
- example: embodiment 8
- type: zoom lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a picture of 36 x 24 mm, from the patent "Zoom lens". The light goes in a
zigzag between mirrors that are not round. Two solid blocks with 2 freeform mirrors each stand on
both sides of the stop, and a negative lens follows. The flat faces next to the stop of embodiment 6
are slightly curved here. The groups move along straight lines, and that zooms the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- z = sum of the coefficients times x^i y^j. There is no base sphere, so the radius is infinity and
  K is 0.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y. The long side
  of the picture is along y.

## System

- Object at infinity.
- Stop: surface 12, diameter 8.00 in all positions.
- Fields, field angle in deg as (x, y): (0, 0), (0, 27.2), (0, -27.2), (18.9, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 26, plane.

| position | d10 | d23 | d25 |
|---|---|---|---|
| 1 | 2 | 16.06 | 19.29 |
| 2 | 3.58 | 11.16 | 34.31 |
| 3 | 2.17 | 5.2 | 69.29 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (14.6, 0), (0, 21.6) and (9.7, 0), (0, 14.4).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -70.000 | 16 | 1.51741 / 52.41 |  |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | -10 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent |
| 7 | coordinate break |  | 16 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -1095.034 | 0 | air | surface 4 in the patent |
| 10 | coordinate break |  | d10 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 0 | air | stop, surface 5 in the patent |
| 13 | coordinate break |  | 2 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 1694.773 | 0 | 1.51741 / 52.41 | surface 6 in the patent |
| 16 | coordinate break |  | 14 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 19 | coordinate break |  | -10 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 22 | coordinate break |  | 16 |  |  |
| 23 | sphere | -30.368 | d23 | air | surface 9 in the patent |
| 24 | sphere | -39.973 | 2.8 | 1.83480 / 42.72 | surface 10 in the patent |
| 25 | sphere | 142.109 | d25 | air | surface 11 in the patent |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 18 | surface 21 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 6.26525e-03 | 5.68104e-03 | 3.42455e-04 | 2.03905e-03 |
| x^0 y^2 | 1.14912e-02 | 4.89298e-03 | -5.69972e-03 | -7.33488e-03 |
| x^2 y^1 | 8.20929e-05 | 1.25831e-05 | 1.29391e-05 | 1.50942e-05 |
| x^0 y^3 | -4.77249e-05 | 1.68581e-05 | -1.25357e-05 | -9.78920e-07 |
| x^4 y^0 | 8.27507e-06 | 3.87963e-06 | 7.06278e-06 | 2.81122e-06 |
| x^2 y^2 | 1.01293e-05 | 3.13563e-06 | 2.91471e-06 | 2.76445e-06 |
| x^0 y^4 | 4.10346e-06 | -2.55210e-08 | -3.47554e-07 | -2.79340e-06 |
| x^4 y^1 | 1.26644e-07 | -2.44966e-08 | -8.96749e-08 | -3.98591e-09 |
| x^2 y^3 | -7.02287e-08 | -2.17112e-08 | 5.06508e-08 | -6.48211e-09 |
| x^0 y^5 | -1.63961e-07 | 4.20901e-09 | 6.35559e-10 | 5.73943e-08 |
| x^6 y^0 | 1.61883e-08 | 4.20862e-10 | -2.91694e-09 | -6.63843e-09 |
| x^4 y^2 | 4.61438e-08 | 1.62318e-09 | -6.12969e-09 | -1.14923e-08 |
| x^2 y^4 | 3.36166e-08 | 1.24354e-10 | 3.88298e-10 | 1.63517e-09 |
| x^0 y^6 | 2.44243e-08 | 8.49458e-10 | -7.42470e-10 | -6.05073e-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.00 | -30.00 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 30.00 | 0 | 0 | tilts first |
| 5 | 0 | -17.32 | -30.00 | 0 | 0 | decenter first |
| 7 | 0 | 17.32 | 30.00 | 0 | 0 | tilts first |
| 8 | 0 | -17.32 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 17.32 | 0 | 0 | 0 | tilts first |
| 11 | 0 | -17.32 | 0 | 0 | 0 | decenter first |
| 13 | 0 | 17.32 | 0 | 0 | 0 | tilts first |
| 14 | 0 | -17.32 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 17.32 | 0 | 0 | 0 | tilts first |
| 17 | 0 | -17.32 | 30.00 | 0 | 0 | decenter first |
| 19 | 0 | 17.32 | -30.00 | 0 | 0 | tilts first |
| 20 | 0 | 0.00 | 30.00 | 0 | 0 | decenter first |
| 22 | 0 | 0 | -30.00 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half height of the picture, x of the chief ray | position 1, field (18.9, 0) | 12 | mm | 0.15 | printed | image size and vertical semifield in the head of the table |
| y1 | half width of the picture, half the distance between the y of the two chief rays | position 1, fields (0, 27.2) and (0, -27.2) | 18 | mm | 0.1 | printed | image size and horizontal semifield in the head of the table |
| x2 | half height of the picture, x of the chief ray | position 2, field (14.6, 0) | 12 | mm | 0.15 | printed | image size and vertical semifield in the head of the table |
| y2 | half width of the picture, half the distance between the y of the two chief rays | position 2, fields (0, 21.6) and (0, -21.6) | 18 | mm | 0.1 | printed | image size and horizontal semifield in the head of the table |
| x3 | half height of the picture, x of the chief ray | position 3, field (9.7, 0) | 12 | mm | 0.15 | printed | image size and vertical semifield in the head of the table |
| y3 | half width of the picture, half the distance between the y of the two chief rays | position 3, fields (0, 14.4) and (0, -14.4) | 18 | mm | 0.1 | printed | image size and horizontal semifield in the head of the table |

## Printed but not compared

- Plots of the blur in FIG. 49 to 51. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.289, 0.337 and 0.386 mm RMS in the three
  positions, on a picture of 36 x 24 mm.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- With the full stop of 8.00 mm the blur is larger than in the plots of the patent, which show less
  than about 0.03 mm. With half the stop it is 0.011, 0.012 and 0.010 mm. So one of the numbers for
  the higher powers is probably wrong. It could not be found.
- The distance D6 is printed 8.00, but the places Z of surfaces 6 and 7 are 14.00 mm apart. Z is
  used. With 8.00 the picture is not centered any more.
- Surface 21: C42 is printed -1.14923e-03, which is about 100,000 times too large, and is read as
  -1.14923e-08. C40 is printed -2.81122e-06 and is used without the minus sign: with it, the picture
  is blurred by half a millimeter. A free fit gives +2.5e-06, and embodiment 6 has +3.17e-06 at this
  place.
