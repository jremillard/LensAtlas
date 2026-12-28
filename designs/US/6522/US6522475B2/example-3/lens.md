# Folded zoom lens with 6 off-axis conic mirrors, 2.8x, 53 to 19 deg

- lens: US6522475B2/example-3
- source: US6522475B2
- example: embodiment 3
- type: zoom lens
- elements: 10
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a small video camera, from the patent "Zoom lens". The light goes in a
zigzag between mirrors that are not round. One solid block with 6 freeform mirrors inside comes
first. Then follow two groups of ordinary round lenses. The groups move along straight lines, and
that zooms the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin t
  / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^i y^j is added. The numbers
  a, b and t stand in the table of the coefficients.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y. The long side
  of the picture is along y.

## System

- Object at infinity.
- Stop: surface 1, diameter 2.5 in all positions.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26.3), (0, -26.3), (20.3, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 82, plane.

| position | d23 | d53 | d80 |
|---|---|---|---|
| 1 | 15.11 | 12.72 | 2.96 |
| 2 | 4.81 | 10.23 | 15.75 |
| 3 | 6.79 | 3.54 | 20.46 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (13.9, 0), (0, 18.2) and (7.0, 0), (0, 9.3).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.12 | air | stop |
| 2 | sphere | -9.470 | 7.5 | 1.58310 / 30.20 |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | 0 | mirror | surface 3 in the patent |
| 5 | coordinate break |  | -7.07 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | off-axis conic | infinity | 0 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 7.27 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 0 | mirror | surface 5 in the patent |
| 11 | coordinate break |  | -9.25 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | off-axis conic | infinity | 0 | mirror | surface 6 in the patent |
| 14 | coordinate break |  | 7.65 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | off-axis conic | infinity | 0 | mirror | surface 7 in the patent |
| 17 | coordinate break |  | -7.14 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | off-axis conic | infinity | 0 | mirror | surface 8 in the patent |
| 20 | coordinate break |  | 7.98 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | 12.397 | 0 | air | surface 9 in the patent |
| 23 | coordinate break |  | d23 |  |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | -18.096 | 0 | 1.56873 / 63.16 | surface 10 in the patent |
| 26 | coordinate break |  | 1.98 |  |  |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | -12.488 | 0 | air | surface 11 in the patent |
| 29 | coordinate break |  | 0.1 |  |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | -22.656 | 0 | 1.62041 / 60.27 | surface 12 in the patent |
| 32 | coordinate break |  | 1.68 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | -11.326 | 0 | air | surface 13 in the patent |
| 35 | coordinate break |  | 0.1 |  |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | 39.448 | 0 | 1.62041 / 60.27 | surface 14 in the patent |
| 38 | coordinate break |  | 1.99 |  |  |
| 39 | coordinate break |  | 0 |  |  |
| 40 | sphere | -16.896 | 0 | air | surface 15 in the patent |
| 41 | coordinate break |  | 0.1 |  |  |
| 42 | coordinate break |  | 0 |  |  |
| 43 | sphere | 7.231 | 0 | 1.62280 / 57.06 | surface 16 in the patent |
| 44 | coordinate break |  | 2.36 |  |  |
| 45 | coordinate break |  | 0 |  |  |
| 46 | sphere | -53.267 | 0 | air | surface 17 in the patent |
| 47 | coordinate break |  | 0.1 |  |  |
| 48 | coordinate break |  | 0 |  |  |
| 49 | sphere | -29.796 | 0 | 1.72151 / 29.24 | surface 18 in the patent |
| 50 | coordinate break |  | 0.5 |  |  |
| 51 | coordinate break |  | 0 |  |  |
| 52 | sphere | 6.222 | 0 | air | surface 19 in the patent |
| 53 | coordinate break |  | d53 |  |  |
| 54 | coordinate break |  | 0 |  |  |
| 55 | sphere | -103.294 | 0 | 1.58913 / 61.18 | surface 20 in the patent |
| 56 | coordinate break |  | 1.48 |  |  |
| 57 | coordinate break |  | 0 |  |  |
| 58 | sphere | -13.173 | 0 | air | surface 21 in the patent |
| 59 | coordinate break |  | 0.1 |  |  |
| 60 | coordinate break |  | 0 |  |  |
| 61 | sphere | 21.609 | 0 | 1.58913 / 61.18 | surface 22 in the patent |
| 62 | coordinate break |  | 1.58 |  |  |
| 63 | coordinate break |  | 0 |  |  |
| 64 | sphere | -56.334 | 0 | air | surface 23 in the patent |
| 65 | coordinate break |  | 0.1 |  |  |
| 66 | coordinate break |  | 0 |  |  |
| 67 | sphere | 19.368 | 0 | 1.60729 / 59.37 | surface 24 in the patent |
| 68 | coordinate break |  | 2.76 |  |  |
| 69 | coordinate break |  | 0 |  |  |
| 70 | sphere | -9.154 | 0 | 1.75520 / 27.51 | surface 25 in the patent |
| 71 | coordinate break |  | 3.2 |  |  |
| 72 | coordinate break |  | 0 |  |  |
| 73 | sphere | -35.784 | 0 | air | surface 26 in the patent |
| 74 | coordinate break |  | 0.1 |  |  |
| 75 | coordinate break |  | 0 |  |  |
| 76 | sphere | 7.883 | 0 | 1.59551 / 39.28 | surface 27 in the patent |
| 77 | coordinate break |  | 0.5 |  |  |
| 78 | coordinate break |  | 0 |  |  |
| 79 | sphere | 7.084 | 0 | air | surface 28 in the patent |
| 80 | coordinate break |  | d80 |  |  |
| 81 | coordinate break |  | 0 |  |  |
| 82 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 7 | surface 10 | surface 13 | surface 16 | surface 19 |
|---|---|---|---|---|---|---|
| a | -1.29771e+01 | -1.29087e+01 | -1.83631e+01 | -1.86729e+00 | 6.95459e+00 | 2.61262e+01 |
| b | -1.91952e+01 | -8.14895e+00 | -2.14773e+01 | 1.86042e+00 | -9.77460e+00 | 1.59224e+01 |
| t (deg) | 2.50000e+01 | -4.67120e+01 | 2.83707e+01 | -2.67346e+01 | 4.22976e+01 | -2.22220e+01 |
| x^2 y^1 | -2.14047e-04 | 1.13391e-03 | 2.04110e-04 | 7.97292e-04 | 1.42273e-03 | 4.47240e-04 |
| x^0 y^3 | 2.25585e-05 | -5.33084e-04 | 3.66045e-05 | 1.77221e-04 | 1.48091e-04 | 4.14325e-05 |
| x^4 y^0 | 1.18194e-05 | 1.53466e-03 | 1.98574e-05 | 4.17627e-05 | 1.80643e-04 | 1.58223e-05 |
| x^2 y^2 | -2.05123e-05 | -2.01069e-04 | -8.35352e-06 | -4.24244e-05 | 4.19020e-05 | -3.07287e-05 |
| x^0 y^4 | 2.44891e-08 | -2.45084e-06 | -4.32368e-07 | -1.31000e-05 | 2.36193e-05 | 3.20699e-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0.00 | -25.00 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 25.00 | 0 | 0 | tilts first |
| 6 | 0 | -8.43 | -3.29 | 0 | 0 | decenter first |
| 8 | 0 | 8.43 | 3.29 | 0 | 0 | tilts first |
| 9 | 0 | -15.30 | 15.05 | 0 | 0 | decenter first |
| 11 | 0 | 15.30 | -15.05 | 0 | 0 | tilts first |
| 12 | 0 | -17.49 | 13.42 | 0 | 0 | decenter first |
| 14 | 0 | 17.49 | -13.42 | 0 | 0 | tilts first |
| 15 | 0 | -23.94 | -2.15 | 0 | 0 | decenter first |
| 17 | 0 | 23.94 | 2.15 | 0 | 0 | tilts first |
| 18 | 0 | -30.94 | -22.22 | 0 | 0 | decenter first |
| 20 | 0 | 30.94 | 22.22 | 0 | 0 | tilts first |
| 21 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 23 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 24 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 26 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 27 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 29 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 30 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 32 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 33 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 35 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 36 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 38 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 39 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 41 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 42 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 44 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 45 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 47 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 48 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 50 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 51 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 53 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 54 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 56 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 57 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 59 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 60 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 62 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 63 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 65 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 66 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 68 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 69 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 71 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 72 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 74 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 75 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 77 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 78 | 0 | -30.94 | 0 | 0 | 0 | decenter first |
| 80 | 0 | 30.94 | 0 | 0 | 0 | tilts first |
| 81 | 0 | -30.94 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half height of the picture, x of the chief ray | position 1, field (20.3, 0) | 1.8 | mm | 0.05 | printed | image size and vertical semifield in the head of the table |
| y1 | half width of the picture, half the distance between the y of the two chief rays | position 1, fields (0, 26.3) and (0, -26.3) | 2.4 | mm | 0.12 | printed | image size and horizontal semifield in the head of the table |
| x2 | half height of the picture, x of the chief ray | position 2, field (13.9, 0) | 1.8 | mm | 0.05 | printed | image size and vertical semifield in the head of the table |
| y2 | half width of the picture, half the distance between the y of the two chief rays | position 2, fields (0, 18.2) and (0, -18.2) | 2.4 | mm | 0.12 | printed | image size and horizontal semifield in the head of the table |
| x3 | half height of the picture, x of the chief ray | position 3, field (7.0, 0) | 1.8 | mm | 0.05 | printed | image size and vertical semifield in the head of the table |
| y3 | half width of the picture, half the distance between the y of the two chief rays | position 3, fields (0, 9.3) and (0, -9.3) | 2.4 | mm | 0.12 | printed | image size and horizontal semifield in the head of the table |

## Printed but not compared

- Plots of the blur in FIG. 11 to 13. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.017, 0.019 and 0.016 mm RMS in the three
  positions, on a picture of 4.8 x 3.6 mm.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- The equation is printed twice in the patent. Before embodiment 1 the first term of the bracket at
  x² reads "4 a cos t", before embodiment 6 it reads "4 a b cos² t". The second one is right: with a
  = b and t = 0 it gives a sphere with the radius a.
- Surface 19: t is printed -22.2220e+01 and is read as -2.22220e+01. In this embodiment t is the
  angle at which the light hits each mirror, and that is 22.24 degrees here. The C40 of surfaces 4
  and 10 is labeled C41 in the text.
