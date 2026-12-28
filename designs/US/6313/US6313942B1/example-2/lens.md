# Folded zoom lens with 14 freeform mirrors, 2.8x, 55 to 20 deg

- lens: US6313942B1/example-2
- source: US6313942B1
- example: numerical example 2
- type: zoom lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: AI

## Description

A thin zoom lens for a small video camera, by Canon, from the patent "Small-sized variable
magnification optical system". The light goes in a zigzag between freeform mirrors, so the whole
zoom is flat. A negative lens and the stop come first. Then follow three solid blocks with 4, 5 and
5 mirrors inside. The groups move along the direction of the incoming light, and that zooms the
picture. The light makes real pictures inside the lens on its way.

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
- Stop: surface 3, diameter 1.30 in position 1; the table has the others.
- Fields, field angle in deg as (x, y): (0, 0), (0, 27.3), (0, -27.3), (21.2, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 78, plane.

| position | stop diameter | d3 | d19 | d40 | d61 |
|---|---|---|---|---|---|
| 1 | 1.30 | 1 | 3.2 | -2.41 | 1.19 |
| 2 | 1.40 | 2.24 | 1.96 | -3.51 | 2.29 |
| 3 | 2.40 | 3.6 | 0.6 | -7.22 | 6 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps in Z between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (14.5, 0), (0, 19) and (7.4, 0), (0, 9.8).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 6.178 | 0.7 | 1.51633 / 64.15 |  |
| 2 | sphere | 3.575 | 2 | air |  |
| 3 | sphere | infinity | d3 | air | stop |
| 4 | sphere | 8.000 | 6 | 1.49171 / 57.40 |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | -3.65 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 7.1 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 13 | coordinate break |  | -3.8 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 16 | coordinate break |  | 10 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -8.094 | 0 | air | surface 9 in the patent |
| 19 | coordinate break |  | d19 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | -14.301 | 0 | 1.49171 / 57.40 | surface 10 in the patent |
| 22 | coordinate break |  | 5 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 0 | mirror | surface 11 in the patent |
| 25 | coordinate break |  | -4 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | 0 | mirror | surface 12 in the patent |
| 28 | coordinate break |  | 6.92 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 0 | mirror | surface 13 in the patent |
| 31 | coordinate break |  | -6.92 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | infinity | 0 | mirror | surface 14 in the patent |
| 34 | coordinate break |  | 4 |  |  |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 0 | mirror | surface 15 in the patent |
| 37 | coordinate break |  | -6 |  |  |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | -14.930 | 0 | air | surface 16 in the patent |
| 40 | coordinate break |  | d40 |  |  |
| 41 | coordinate break |  | 0 |  |  |
| 42 | sphere | 7.534 | 0 | 1.49171 / 57.40 | surface 17 in the patent |
| 43 | coordinate break |  | -6 |  |  |
| 44 | coordinate break |  | 0 |  |  |
| 45 | XY polynomial | infinity | 0 | mirror | surface 18 in the patent |
| 46 | coordinate break |  | 4 |  |  |
| 47 | coordinate break |  | 0 |  |  |
| 48 | XY polynomial | infinity | 0 | mirror | surface 19 in the patent |
| 49 | coordinate break |  | -6.93 |  |  |
| 50 | coordinate break |  | 0 |  |  |
| 51 | XY polynomial | infinity | 0 | mirror | surface 20 in the patent |
| 52 | coordinate break |  | 6.93 |  |  |
| 53 | coordinate break |  | 0 |  |  |
| 54 | XY polynomial | infinity | 0 | mirror | surface 21 in the patent |
| 55 | coordinate break |  | -4 |  |  |
| 56 | coordinate break |  | 0 |  |  |
| 57 | XY polynomial | infinity | 0 | mirror | surface 22 in the patent |
| 58 | coordinate break |  | 6 |  |  |
| 59 | coordinate break |  | 0 |  |  |
| 60 | sphere | infinity | 0 | air | surface 23 in the patent |
| 61 | coordinate break |  | d61 |  |  |
| 62 | coordinate break |  | 0 |  |  |
| 63 | sphere | infinity | 0 | 1.51400 / 70.00 | surface 24 in the patent |
| 64 | coordinate break |  | 2.08 |  |  |
| 65 | coordinate break |  | 0 |  |  |
| 66 | sphere | infinity | 0 | 1.52000 / 74.00 | surface 25 in the patent |
| 67 | coordinate break |  | 1.6 |  |  |
| 68 | coordinate break |  | 0 |  |  |
| 69 | sphere | infinity | 0 | air | surface 26 in the patent |
| 70 | coordinate break |  | 1 |  |  |
| 71 | coordinate break |  | 0 |  |  |
| 72 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 27 in the patent |
| 73 | coordinate break |  | 0.8 |  |  |
| 74 | coordinate break |  | 0 |  |  |
| 75 | sphere | infinity | 0 | air | surface 28 in the patent |
| 76 | coordinate break |  | 0.91 |  |  |
| 77 | coordinate break |  | 0 |  |  |
| 78 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 15 | surface 24 | surface 27 | surface 30 | surface 33 | surface 36 | surface 45 | surface 48 | surface 51 | surface 54 | surface 57 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -6.88526e-02 | 4.05535e-02 | -2.25708e-02 | 3.35016e-02 | -4.20556e-02 | 6.11333e-03 | -3.63945e-02 | -3.30557e-02 | -4.32725e-02 | 1.70099e-02 | 1.63259e-02 | 3.95082e-02 | 6.39762e-02 | 3.52073e-02 |
| x^0 y^2 | -2.10440e-02 | 3.01751e-02 | -2.96565e-02 | 5.12990e-02 | -3.55122e-02 | -1.41192e-02 | -2.17200e-02 | -4.69754e-03 | -2.44735e-02 | 2.46685e-02 | 1.91547e-02 | 3.04540e-02 | 1.83456e-02 | 2.08626e-02 |
| x^2 y^1 | -1.46872e-03 | 6.66467e-03 | -5.92886e-03 | 1.89263e-03 | -1.81869e-03 | 2.26429e-03 | -2.35042e-03 | 9.87897e-03 | -7.05429e-04 | 1.27814e-03 | -1.01916e-03 | 7.35847e-04 | -5.22449e-03 | -1.08183e-03 |
| x^0 y^3 | 1.83699e-03 | -9.72322e-04 | 3.19727e-05 | -8.63164e-04 | 3.14719e-05 | -2.22136e-04 | 2.99814e-04 | -2.12404e-04 | 1.29214e-05 | -1.07447e-04 | -1.99806e-04 | -1.70729e-04 | 1.55164e-04 | -2.21145e-04 |
| x^4 y^0 | -4.21790e-04 | 5.21673e-04 | -1.22342e-04 | 2.15995e-05 | -1.67091e-04 | 4.34677e-04 | -1.35757e-04 | 1.56530e-03 | -8.53259e-05 | -9.11962e-05 | -2.60931e-04 | 6.92769e-05 | 2.26637e-03 | 1.59696e-04 |
| x^2 y^2 | -5.82208e-04 | 1.32485e-04 | 3.57027e-04 | 7.22598e-05 | -1.52031e-04 | -8.21339e-05 | -2.47845e-05 | 1.45151e-03 | -1.21232e-04 | -9.43105e-05 | -8.00207e-04 | -2.48107e-06 | 7.47137e-05 | 4.95072e-06 |
| x^0 y^4 | 1.34949e-04 | 1.40569e-04 | 2.14567e-04 | 2.28926e-04 | -5.61765e-05 | -1.40277e-04 | -5.77814e-05 | 2.91489e-06 | -3.96652e-05 | -4.75274e-05 | 2.80852e-04 | 5.22719e-05 | 1.22578e-04 | 1.82605e-05 |
| x^4 y^1 | 8.29155e-05 | -8.53945e-05 | 5.48399e-05 | -1.61267e-05 |  |  |  |  |  |  |  |  |  |  |
| x^2 y^3 | -8.37809e-05 | -1.85290e-05 | 9.98206e-06 | 2.33569e-05 |  |  |  |  |  |  |  |  |  |  |
| x^0 y^5 | -5.37823e-06 | -4.72601e-05 | -2.22202e-05 | -2.81376e-06 |  |  |  |  |  |  |  |  |  |  |
| x^6 y^0 | 1.43427e-05 | -2.58044e-05 | 9.43292e-07 | -1.50908e-06 |  |  |  |  |  |  |  |  |  |  |
| x^4 y^2 | -3.09610e-05 | -1.36321e-05 | -6.42052e-06 | -8.62955e-06 |  |  |  |  |  |  |  |  |  |  |
| x^2 y^4 | -9.32652e-06 | -3.79418e-06 | -5.28163e-05 | 2.94772e-06 |  |  |  |  |  |  |  |  |  |  |
| x^0 y^6 | -5.56652e-06 | 5.26656e-06 | -6.53759e-05 | -7.57749e-07 |  |  |  |  |  |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0.00 | -30.00 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 30.00 | 0 | 0 | tilts first |
| 8 | 0 | -6.32 | -30.00 | 0 | 0 | decenter first |
| 10 | 0 | 6.32 | 30.00 | 0 | 0 | tilts first |
| 11 | 0 | -6.32 | -30.00 | 0 | 0 | decenter first |
| 13 | 0 | 6.32 | 30.00 | 0 | 0 | tilts first |
| 14 | 0 | -12.90 | -30.00 | 0 | 0 | decenter first |
| 16 | 0 | 12.90 | 30.00 | 0 | 0 | tilts first |
| 17 | 0 | -12.90 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 12.90 | 0 | 0 | 0 | tilts first |
| 20 | 0 | -12.90 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 12.90 | 0 | 0 | 0 | tilts first |
| 23 | 0 | -12.90 | 30.00 | 0 | 0 | decenter first |
| 25 | 0 | 12.90 | -30.00 | 0 | 0 | tilts first |
| 26 | 0 | -5.98 | 15.00 | 0 | 0 | decenter first |
| 28 | 0 | 5.98 | -15.00 | 0 | 0 | tilts first |
| 29 | 0 | -1.98 | 0 | 0 | 0 | decenter first |
| 31 | 0 | 1.98 | 0 | 0 | 0 | tilts first |
| 32 | 0 | 2.02 | -15.00 | 0 | 0 | decenter first |
| 34 | 0 | -2.02 | 15.00 | 0 | 0 | tilts first |
| 35 | 0 | 8.95 | -30.00 | 0 | 0 | decenter first |
| 37 | 0 | -8.95 | 30.00 | 0 | 0 | tilts first |
| 38 | 0 | 8.95 | 0 | 0 | 0 | decenter first |
| 40 | 0 | -8.95 | 0 | 0 | 0 | tilts first |
| 41 | 0 | 8.95 | 0 | 0 | 0 | decenter first |
| 43 | 0 | -8.95 | 0 | 0 | 0 | tilts first |
| 44 | 0 | 8.95 | -30.00 | 0 | 0 | decenter first |
| 46 | 0 | -8.95 | 30.00 | 0 | 0 | tilts first |
| 47 | 0 | 15.88 | -15.00 | 0 | 0 | decenter first |
| 49 | 0 | -15.88 | 15.00 | 0 | 0 | tilts first |
| 50 | 0 | 19.88 | 0 | 0 | 0 | decenter first |
| 52 | 0 | -19.88 | 0 | 0 | 0 | tilts first |
| 53 | 0 | 23.88 | 15.00 | 0 | 0 | decenter first |
| 55 | 0 | -23.88 | -15.00 | 0 | 0 | tilts first |
| 56 | 0 | 30.81 | 30.00 | 0 | 0 | decenter first |
| 58 | 0 | -30.81 | -30.00 | 0 | 0 | tilts first |
| 59 | 0 | 30.81 | 0 | 0 | 0 | decenter first |
| 61 | 0 | -30.81 | 0 | 0 | 0 | tilts first |
| 62 | 0 | 30.81 | 0 | 0 | 0 | decenter first |
| 64 | 0 | -30.81 | 0 | 0 | 0 | tilts first |
| 65 | 0 | 30.81 | 0 | 0 | 0 | decenter first |
| 67 | 0 | -30.81 | 0 | 0 | 0 | tilts first |
| 68 | 0 | 30.81 | 0 | 0 | 0 | decenter first |
| 70 | 0 | -30.81 | 0 | 0 | 0 | tilts first |
| 71 | 0 | 30.81 | 0 | 0 | 0 | decenter first |
| 73 | 0 | -30.81 | 0 | 0 | 0 | tilts first |
| 74 | 0 | 30.81 | 0 | 0 | 0 | decenter first |
| 76 | 0 | -30.81 | 0 | 0 | 0 | tilts first |
| 77 | 0 | 30.81 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half height of the picture, x of the chief ray | position 1, field (21.2, 0) | 1.41 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| y1 | half width of the picture, half the distance between the y of the two chief rays | position 1, fields (0, 27.3) and (0, -27.3) | 1.88 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| x2 | half height of the picture, x of the chief ray | position 2, field (14.5, 0) | 1.41 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| y2 | half width of the picture, half the distance between the y of the two chief rays | position 2, fields (0, 19) and (0, -19) | 1.88 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| x3 | half height of the picture, x of the chief ray | position 3, field (7.4, 0) | 1.41 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| y3 | half width of the picture, half the distance between the y of the two chief rays | position 3, fields (0, 9.8) and (0, -9.8) | 1.88 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |

## Printed but not compared

- Plots of the blur in FIG. 16 to 18, 22 to 24, 28 to 30, 56 to 58, 62 to 64 and 70 to 72. See the
  PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.006, 0.004 and 0.007 mm RMS in the three
  positions, on a picture 3.76 mm wide.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- The later patents of the family print two more numbers of surface 51 and others a little
  differently in their text versions. The numbers here are those of this patent, except C03 of
  surface 51, which is printed with e-94 for e-04.
- The stop has Y = 0.09 in the patent. 0.00 is used: with it the ray along the axis meets every
  surface at its origin, with 0.09 it misses some by up to 0.3 mm.
- Surface 36 is printed with the index 1. It lies inside the glass block, so the glass of the block
  is kept.
