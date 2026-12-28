# Folded zoom lens with 14 freeform mirrors, 2.8x, 55 to 20 deg

- lens: US6313942B1/example-4
- source: US6313942B1
- example: numerical example 4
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
- Image: surface 81, plane.

| position | stop diameter | d19 | d40 | d61 |
|---|---|---|---|---|
| 1 | 1.30 | 4.06 | -2.4 | 1.73 |
| 2 | 1.40 | 2.53 | -2.71 | 3.57 |
| 3 | 2.40 | 0.6 | -5.34 | 8.13 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps in Z between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (14.5, 0), (0, 19) and (7.4, 0), (0, 9.8).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 6.168 | 0.66 | 1.51633 / 64.15 |  |
| 2 | sphere | 3.604 | 2 | air |  |
| 3 | sphere | infinity | 1 | air | stop |
| 4 | sphere | 8.000 | 6 | 1.49171 / 57.40 |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | -3.7 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 7 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 13 | coordinate break |  | -3.7 |  |  |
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
| 28 | coordinate break |  | 6.93 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 0 | mirror | surface 13 in the patent |
| 31 | coordinate break |  | -6.93 |  |  |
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
| 49 | coordinate break |  | -6.92 |  |  |
| 50 | coordinate break |  | 0 |  |  |
| 51 | XY polynomial | infinity | 0 | mirror | surface 20 in the patent |
| 52 | coordinate break |  | 6.92 |  |  |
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
| 66 | sphere | infinity | 0 | air | surface 25 in the patent |
| 67 | coordinate break |  | 0 |  |  |
| 68 | coordinate break |  | 0 |  |  |
| 69 | sphere | infinity | 0 | 1.52000 / 74.00 | surface 26 in the patent |
| 70 | coordinate break |  | 1.6 |  |  |
| 71 | coordinate break |  | 0 |  |  |
| 72 | sphere | infinity | 0 | air | surface 27 in the patent |
| 73 | coordinate break |  | 1 |  |  |
| 74 | coordinate break |  | 0 |  |  |
| 75 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 28 in the patent |
| 76 | coordinate break |  | 0.8 |  |  |
| 77 | coordinate break |  | 0 |  |  |
| 78 | sphere | infinity | 0 | air | surface 29 in the patent |
| 79 | coordinate break |  | 0.91 |  |  |
| 80 | coordinate break |  | 0 |  |  |
| 81 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 15 | surface 24 | surface 27 | surface 30 | surface 33 | surface 36 | surface 45 | surface 48 | surface 51 | surface 54 | surface 57 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -6.93059e-02 | 4.25914e-02 | -2.79739e-02 | 3.05881e-02 | -4.23355e-02 | -2.53367e-03 | -4.05649e-02 | -4.16062e-02 | -4.37423e-02 | 1.51580e-02 | 1.99007e-02 | 4.11529e-02 | 7.57535e-02 | 3.42531e-02 |
| x^0 y^2 | -2.48795e-02 | 2.57868e-02 | -3.32169e-02 | 5.18661e-02 | -3.36682e-02 | -8.45125e-03 | -2.14116e-02 | -3.32218e-03 | -2.41680e-02 | 2.51483e-02 | 1.595911e-02 | 3.09393e-02 | 2.01137e-02 | 1.94558e-02 |
| x^2 y^1 | -1.68160e-03 | 4.81265e-03 | -4.74552e-03 | 1.89622e-03 | -1.31841e-03 | 2.73698e-03 | -2.94840e-03 | 1.23956e-02 | -4.16500e-04 | 1.98560e-03 | -3.88447e-03 | 3.72684e-04 | -8.04032e-03 | -1.04434e-03 |
| x^0 y^3 | 5.73301e-04 | -1.22602e-03 | 1.26172e-04 | -7.39583e-04 | -3.58878e-05 | -1.24138e-03 | 7.57771e-04 | -1.88788e-04 | -5.81282e-05 | -4.43147e-04 | 2.33671e-04 | -1.45588e-04 | 1.37833e-04 | -3.77644e-04 |
| x^4 y^0 | -4.65288e-04 | -3.48277e-04 | -2.51179e-04 | -2.30108e-05 | -1.38018e-04 | -2.12308e-04 | -1.13097e-04 | 7.74804e-04 | -9.40307e-05 | -2.21638e-04 | -2.62688e-04 | 7.42443e-05 | 1.84743e-03 | 9.48100e-05 |
| x^2 y^2 | -2.62542e-04 | -4.29430e-04 | 3.07151e-04 | 2.51407e-04 | 1.22212e-06 | 3.34562e-04 | 4.30439e-05 | 8.52794e-04 | -1.41119e-04 | -4.64797e-04 | -1.24441e-03 | 3.92704e-05 | -1.16036e-04 | 6.08001e-05 |
| x^0 y^4 | 9.86673e-05 | 2.82052e-05 | -6.48835e-06 | 3.23835e-04 | -4.76471e-05 | -2.30027e-04 | -1.10645e-04 | 1.17299e-05 | -3.44370e-05 | -2.88674e-05 | 1.42672e-04 | 5.42962e-05 | 1.60523e-04 | 2.05664e-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0.00 | -30.00 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 30.00 | 0 | 0 | tilts first |
| 8 | 0 | -6.41 | -30.00 | 0 | 0 | decenter first |
| 10 | 0 | 6.41 | 30.00 | 0 | 0 | tilts first |
| 11 | 0 | -6.41 | -30.00 | 0 | 0 | decenter first |
| 13 | 0 | 6.41 | 30.00 | 0 | 0 | tilts first |
| 14 | 0 | -12.82 | -30.00 | 0 | 0 | decenter first |
| 16 | 0 | 12.82 | 30.00 | 0 | 0 | tilts first |
| 17 | 0 | -12.82 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 12.82 | 0 | 0 | 0 | tilts first |
| 20 | 0 | -12.82 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 12.82 | 0 | 0 | 0 | tilts first |
| 23 | 0 | -12.82 | 30.00 | 0 | 0 | decenter first |
| 25 | 0 | 12.82 | -30.00 | 0 | 0 | tilts first |
| 26 | 0 | -5.89 | 15.00 | 0 | 0 | decenter first |
| 28 | 0 | 5.89 | -15.00 | 0 | 0 | tilts first |
| 29 | 0 | -1.89 | 0 | 0 | 0 | decenter first |
| 31 | 0 | 1.89 | 0 | 0 | 0 | tilts first |
| 32 | 0 | 2.11 | -15.00 | 0 | 0 | decenter first |
| 34 | 0 | -2.11 | 15.00 | 0 | 0 | tilts first |
| 35 | 0 | 9.04 | -30.00 | 0 | 0 | decenter first |
| 37 | 0 | -9.04 | 30.00 | 0 | 0 | tilts first |
| 38 | 0 | 9.04 | 0 | 0 | 0 | decenter first |
| 40 | 0 | -9.04 | 0 | 0 | 0 | tilts first |
| 41 | 0 | 9.04 | 0 | 0 | 0 | decenter first |
| 43 | 0 | -9.04 | 0 | 0 | 0 | tilts first |
| 44 | 0 | 9.04 | -30.00 | 0 | 0 | decenter first |
| 46 | 0 | -9.04 | 30.00 | 0 | 0 | tilts first |
| 47 | 0 | 15.97 | -15.00 | 0 | 0 | decenter first |
| 49 | 0 | -15.97 | 15.00 | 0 | 0 | tilts first |
| 50 | 0 | 19.97 | 0 | 0 | 0 | decenter first |
| 52 | 0 | -19.97 | 0 | 0 | 0 | tilts first |
| 53 | 0 | 23.97 | 15.00 | 0 | 0 | decenter first |
| 55 | 0 | -23.97 | -15.00 | 0 | 0 | tilts first |
| 56 | 0 | 30.90 | 30.00 | 0 | 0 | decenter first |
| 58 | 0 | -30.90 | -30.00 | 0 | 0 | tilts first |
| 59 | 0 | 30.90 | 0 | 0 | 0 | decenter first |
| 61 | 0 | -30.90 | 0 | 0 | 0 | tilts first |
| 62 | 0 | 30.90 | 0 | 0 | 0 | decenter first |
| 64 | 0 | -30.90 | 0 | 0 | 0 | tilts first |
| 65 | 0 | 30.90 | 0 | 0 | 0 | decenter first |
| 67 | 0 | -30.90 | 0 | 0 | 0 | tilts first |
| 68 | 0 | 30.90 | 0 | 0 | 0 | decenter first |
| 70 | 0 | -30.90 | 0 | 0 | 0 | tilts first |
| 71 | 0 | 30.90 | 0 | 0 | 0 | decenter first |
| 73 | 0 | -30.90 | 0 | 0 | 0 | tilts first |
| 74 | 0 | 30.90 | 0 | 0 | 0 | decenter first |
| 76 | 0 | -30.90 | 0 | 0 | 0 | tilts first |
| 77 | 0 | 30.90 | 0 | 0 | 0 | decenter first |
| 79 | 0 | -30.90 | 0 | 0 | 0 | tilts first |
| 80 | 0 | 30.90 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half height of the picture, x of the chief ray | position 1, field (21.2, 0) | 1.41 | mm | 0.1 | printed | image size 3.76 x 2.82 mm in the head of the table |
| y1 | half width of the picture, half the distance between the y of the two chief rays | position 1, fields (0, 27.3) and (0, -27.3) | 1.88 | mm | 0.1 | printed | image size 3.76 x 2.82 mm in the head of the table |
| x2 | half height of the picture, x of the chief ray | position 2, field (14.5, 0) | 1.41 | mm | 0.1 | printed | image size 3.76 x 2.82 mm in the head of the table |
| y2 | half width of the picture, half the distance between the y of the two chief rays | position 2, fields (0, 19) and (0, -19) | 1.88 | mm | 0.1 | printed | image size 3.76 x 2.82 mm in the head of the table |
| x3 | half height of the picture, x of the chief ray | position 3, field (7.4, 0) | 1.41 | mm | 0.1 | printed | image size 3.76 x 2.82 mm in the head of the table |
| y3 | half width of the picture, half the distance between the y of the two chief rays | position 3, fields (0, 9.8) and (0, -9.8) | 1.88 | mm | 0.1 | printed | image size 3.76 x 2.82 mm in the head of the table |

## Printed but not compared

- Plots of the blur in FIG. 16 to 18, 22 to 24, 28 to 30, 56 to 58, 62 to 64 and 70 to 72. See the
  PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.007, 0.006 and 0.005 mm RMS in the three
  positions, on a picture 3.76 mm wide.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- Surface 51: this patent prints the index 1.49471, a misprint for 1.49171 as in the rest of the
  block and in the other patents of the family. The certificate of correction at the end of the PDF
  says so too.
- At the telephoto end the picture comes out 12 % too high, but sharp. The reason is not known. So
  the expected value `x3` is doubtful.
