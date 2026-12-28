# Folded zoom lens with 4 freeform mirrors, 1.9x, 54 to 29 deg

- lens: US6522475B2/example-6
- source: US6522475B2
- example: embodiment 6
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
both sides of the stop, and a negative lens follows. The groups move along straight lines, and that
zooms the picture.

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

| position | d23 | d25 |
|---|---|---|
| 1 | 16.38 | 19.22 |
| 2 | 11.59 | 33.77 |
| 3 | 5.58 | 69.22 |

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
| 9 | sphere | infinity | 0 | air | surface 4 in the patent |
| 10 | coordinate break |  | 2 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 0 | air | stop, surface 5 in the patent |
| 13 | coordinate break |  | 2 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | 1.51741 / 52.41 | surface 6 in the patent |
| 16 | coordinate break |  | 14 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 19 | coordinate break |  | -10 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 22 | coordinate break |  | 16 |  |  |
| 23 | sphere | -30.024 | d23 | air | surface 9 in the patent |
| 24 | sphere | -34.943 | 2.8 | 1.83480 / 42.72 | surface 10 in the patent |
| 25 | sphere | 262.245 | d25 | air | surface 11 in the patent |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 18 | surface 21 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 6.60704e-03 | 6.08577e-03 | 6.78303e-04 | 2.18969e-03 |
| x^0 y^2 | 1.17370e-02 | 4.78752e-03 | -6.10763e-03 | -8.05505e-03 |
| x^2 y^1 | 3.17239e-05 | -2.48947e-05 | -2.95023e-05 | -1.86649e-05 |
| x^0 y^3 | -8.20960e-05 | 8.04000e-06 | -2.10107e-05 | -2.78436e-05 |
| x^4 y^0 | 8.12432e-06 | 3.62312e-06 | 8.04608e-06 | 3.17321e-06 |
| x^2 y^2 | 1.70696e-05 | 5.58110e-06 | 5.68199e-06 | 6.81965e-06 |
| x^0 y^4 | 4.42532e-06 | -8.47604e-08 | -4.32906e-07 | -3.36701e-06 |
| x^4 y^1 | 5.28528e-08 | -1.93993e-08 | -1.36560e-07 | 1.52834e-08 |
| x^2 y^3 | -4.57659e-07 | -8.90555e-08 | -1.01568e-07 | -1.17535e-08 |
| x^0 y^5 | -1.95325e-07 | 3.57983e-09 | -6.44143e-09 | 2.21811e-08 |
| x^6 y^0 | 2.85711e-08 | 5.94017e-09 | -7.66468e-09 | -8.28707e-09 |
| x^4 y^2 | 6.05424e-08 | 1.86232e-09 | -4.18606e-09 | -1.57102e-08 |
| x^2 y^4 | 5.50930e-08 | 2.72588e-09 | 2.17578e-09 | 1.70935e-09 |
| x^0 y^6 | 1.43266e-08 | -2.14023e-10 | -4.76639e-10 | -6.42291e-09 |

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

- Plots of the blur in FIG. 37 to 39. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.133, 0.117 and 0.121 mm RMS in the three
  positions, on a picture of 36 x 24 mm.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- With the full stop of 8.00 mm the blur is larger than in the plots of the patent, which show less
  than about 0.03 mm. With half the stop it is 0.009, 0.007 and 0.009 mm. So one of the numbers for
  the higher powers is probably wrong. It could not be found.
- The distance D6 is printed 8.00, but the places Z of surfaces 6 and 7 are 14.00 mm apart. Z is
  used. With 8.00 the picture is not centered any more.
