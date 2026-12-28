# Folded zoom lens with 4 freeform mirrors, 1.9x, 54 to 29 deg

- lens: US6522475B2/example-7
- source: US6522475B2
- example: embodiment 7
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
both sides of the stop, and a positive lens follows. The path through the first block differs from
that of embodiment 6. The groups move along straight lines, and that zooms the picture.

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
- Image: surface 33, plane.

| position | d25 | d31 |
|---|---|---|
| 1 | 16.42 | 20.28 |
| 2 | 11.92 | 34.79 |
| 3 | 6.3 | 70.28 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (14.6, 0), (0, 21.6) and (9.7, 0), (0, 14.4).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -60.000 | 16 | 1.51741 / 52.41 |  |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | -9.51 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 0 | air | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 0 | air | stop, surface 5 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | 1.51741 / 52.41 | surface 6 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 19 | coordinate break |  | -10.92 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 22 | coordinate break |  | 20 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | -35.226 | 0 | air | surface 9 in the patent |
| 25 | coordinate break |  | d25 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | -42.989 | 0 | 1.83480 / 42.72 | surface 10 in the patent |
| 28 | coordinate break |  | 2.8 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | 94.318 | 0 | air | surface 11 in the patent |
| 31 | coordinate break |  | d31 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 18 | surface 21 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.52002e-04 | -9.56998e-04 | -2.21093e-03 | 1.92964e-03 |
| x^0 y^2 | 1.79244e-02 | 6.97073e-03 | -8.55985e-03 | -1.36422e-02 |
| x^2 y^1 | -4.53461e-05 | -4.53546e-05 | -3.52367e-05 | -6.64828e-05 |
| x^0 y^3 | 2.91478e-04 | 6.11813e-05 | 1.12454e-05 | 2.54697e-04 |
| x^4 y^0 | -2.71165e-07 | -3.32310e-07 | 8.68966e-07 | 1.78974e-07 |
| x^2 y^2 | -2.99463e-06 | -1.86658e-06 | -1.96530e-06 | -3.77447e-06 |
| x^0 y^4 | -6.15025e-06 | -4.08851e-06 | -2.60229e-07 | -9.76231e-06 |
| x^4 y^1 | -1.48849e-08 | 2.53765e-08 | -1.05985e-08 | 7.87360e-10 |
| x^2 y^3 | 1.86002e-07 | 6.29105e-08 | -4.59509e-08 | -1.79772e-07 |
| x^0 y^5 | 1.04508e-06 | 3.03036e-07 | -1.79083e-09 | 4.48426e-07 |
| x^6 y^0 | 6.59757e-09 | 1.64066e-08 | -1.94830e-09 | -3.30943e-09 |
| x^4 y^2 | -7.46787e-09 | -1.04366e-08 | -3.41218e-10 | -4.44809e-09 |
| x^2 y^4 | 8.65582e-09 | -3.65030e-09 | -3.24982e-09 | -9.64066e-09 |
| x^0 y^6 | 7.13288e-08 | -1.24765e-08 | -1.47512e-09 | -4.46303e-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.00 | -28.00 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 28.00 | 0 | 0 | tilts first |
| 5 | 0 | -14.09 | -73.00 | 0 | 0 | decenter first |
| 7 | 0 | 14.09 | 73.00 | 0 | 0 | tilts first |
| 8 | 0 | 9.91 | -90.00 | 0 | 0 | decenter first |
| 10 | 0 | -9.91 | 90.00 | 0 | 0 | tilts first |
| 11 | 0 | 11.91 | -90.00 | 0 | 0 | decenter first |
| 13 | 0 | -11.91 | 90.00 | 0 | 0 | tilts first |
| 14 | 0 | 13.91 | -90.00 | 0 | 0 | decenter first |
| 16 | 0 | -13.91 | 90.00 | 0 | 0 | tilts first |
| 17 | 0 | 35.91 | -70.00 | 0 | 0 | decenter first |
| 19 | 0 | -35.91 | 70.00 | 0 | 0 | tilts first |
| 20 | 0 | 22.88 | -25.00 | 0 | 0 | decenter first |
| 22 | 0 | -22.88 | 25.00 | 0 | 0 | tilts first |
| 23 | 0 | 22.88 | 0 | 0 | 0 | decenter first |
| 25 | 0 | -22.88 | 0 | 0 | 0 | tilts first |
| 26 | 0 | 22.88 | 0 | 0 | 0 | decenter first |
| 28 | 0 | -22.88 | 0 | 0 | 0 | tilts first |
| 29 | 0 | 22.88 | 0 | 0 | 0 | decenter first |
| 31 | 0 | -22.88 | 0 | 0 | 0 | tilts first |
| 32 | 0 | 22.88 | 0 | 0 | 0 | decenter first |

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

- Plots of the blur in FIG. 43 to 45. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.014, 0.008 and 0.011 mm RMS in the three
  positions, on a picture of 36 x 24 mm.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- The distance D6 is printed 16.00, but the places Y of surfaces 6 and 7 are 22.00 mm apart. Y is
  used.
- The middle of the picture lies 0.09 to 0.18 mm beside the axis of the last lens, on a picture 36
  mm wide. In the embodiments 6 and 8 it lies there to 0.004 mm. So one of the numbers is probably
  slightly wrong. It could not be found.
- The term x^0 y^6 of surface 21 is printed as -4.46303e-03, in the text and on the page. It is
  taken as -4.46303e-08 here. With the printed number the spot on the axis is 5.8 mm, with the
  changed one 0.009 mm.
