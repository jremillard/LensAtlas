# Folded zoom lens with 6 off-axis conic mirrors, 2.8x, 41 to 14 deg

- lens: US6522475B2/example-2
- source: US6522475B2
- example: embodiment 2
- type: zoom lens
- elements: 10
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a small video camera, from the patent "Zoom lens". The light goes in a
zigzag between mirrors that are not round. One solid block with 6 freeform mirrors inside comes
first. It sends the light out sideways, to two groups of ordinary round lenses. The groups move
along straight lines, and that zooms the picture.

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y. The short
  side of the picture is along y.

## System

- Object at infinity.
- Stop: surface 1, diameter 2.4 in all positions.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 42, plane.

| position | d22 | d32 | d41 |
|---|---|---|---|
| 1 | 11.07 | 12.38 | 4.69 |
| 2 | 4.68 | 8.75 | 14.71 |
| 3 | 6.29 | 1.43 | 20.42 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps between two surfaces, the distances that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (18.2, 0), (0, 13.9) and (9.3, 0), (0, 7.0).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.25 | air | stop |
| 2 | sphere | infinity | 6.75 | 1.51633 / 64.15 |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | 0 | mirror | surface 3 in the patent |
| 5 | coordinate break |  | -5.58 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | off-axis conic | infinity | 0 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 7.89 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 0 | mirror | surface 5 in the patent |
| 11 | coordinate break |  | -7.06 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | off-axis conic | infinity | 0 | mirror | surface 6 in the patent |
| 14 | coordinate break |  | 5.42 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | off-axis conic | infinity | 0 | mirror | surface 7 in the patent |
| 17 | coordinate break |  | -8.99 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | off-axis conic | infinity | 0 | mirror | surface 8 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | -14.692 | d22 | air | surface 9 in the patent |
| 23 | sphere | -15.785 | 1.97 | 1.56873 / 63.16 | surface 10 in the patent |
| 24 | sphere | -9.916 | 0.1 | air | surface 11 in the patent |
| 25 | sphere | 806.578 | 1.69 | 1.62041 / 60.27 | surface 12 in the patent |
| 26 | sphere | -19.136 | 0.1 | air | surface 13 in the patent |
| 27 | sphere | 24.764 | 1.99 | 1.62041 / 60.27 | surface 14 in the patent |
| 28 | sphere | -26.101 | 0.1 | air | surface 15 in the patent |
| 29 | sphere | 7.532 | 2.36 | 1.62280 / 57.06 | surface 16 in the patent |
| 30 | sphere | -123.778 | 0.1 | air | surface 17 in the patent |
| 31 | sphere | -52.093 | 0.5 | 1.72151 / 29.24 | surface 18 in the patent |
| 32 | sphere | 5.947 | d32 | air | surface 19 in the patent |
| 33 | sphere | 113.146 | 1.49 | 1.58913 / 61.18 | surface 20 in the patent |
| 34 | sphere | -19.210 | 0.1 | air | surface 21 in the patent |
| 35 | sphere | 16.059 | 1.58 | 1.58913 / 61.18 | surface 22 in the patent |
| 36 | sphere | -106.475 | 0.1 | air | surface 23 in the patent |
| 37 | sphere | 16.867 | 2.75 | 1.60729 / 59.37 | surface 24 in the patent |
| 38 | sphere | -7.880 | 3.2 | 1.75520 / 27.51 | surface 25 in the patent |
| 39 | sphere | -23.891 | 0.1 | air | surface 26 in the patent |
| 40 | sphere | 6.381 | 0.5 | 1.59551 / 39.28 | surface 27 in the patent |
| 41 | sphere | 5.013 | d41 | air | surface 28 in the patent |
| 42 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 7 | surface 10 | surface 13 | surface 16 | surface 19 |
|---|---|---|---|---|---|---|
| a | -3.59218e+01 | -4.46438e+00 | -1.27855e+01 | -9.17197e+00 | -1.38671e+01 | -7.36361e+01 |
| b | -9.56407e+00 | 7.31244e+00 | -2.36243e+01 | -4.60643e+01 | -2.68360e+01 | 5.55994e+01 |
| t (deg) | 2.62788e+01 | 1.05955e+01 | 1.82299e+01 | 1.12881e+01 | 1.23619e+01 | 7.05431e+01 |
| x^2 y^1 | 1.09040e-04 | 1.15143e-04 | 4.24795e-05 | -8.69345e-04 | -3.07799e-04 | -1.97414e-03 |
| x^0 y^3 | -3.28591e-04 | -8.43331e-04 | 4.49533e-05 | 8.58718e-05 | 1.27133e-05 | -1.26030e-04 |
| x^4 y^0 | 7.31472e-05 | -3.91919e-04 | -1.65426e-04 | -1.26913e-03 | -8.71918e-05 | -3.06310e-04 |
| x^2 y^2 | 7.33327e-05 | -1.32799e-03 | -1.26579e-04 | -9.83897e-04 | -5.67380e-05 | -2.60272e-05 |
| x^0 y^4 | 3.02002e-05 | -4.92526e-04 | -2.72263e-05 | -3.09227e-04 | -8.55028e-06 | 2.06017e-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0.00 | -25.18 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 25.18 | 0 | 0 | tilts first |
| 6 | 0 | -6.74 | -12.37 | 0 | 0 | decenter first |
| 8 | 0 | 6.74 | 12.37 | 0 | 0 | tilts first |
| 9 | 0 | -10.52 | -5.31 | 0 | 0 | decenter first |
| 11 | 0 | 10.52 | 5.31 | 0 | 0 | tilts first |
| 12 | 0 | -15.70 | 7.76 | 0 | 0 | decenter first |
| 14 | 0 | 15.70 | -7.76 | 0 | 0 | tilts first |
| 15 | 0 | -22.57 | 27.54 | 0 | 0 | decenter first |
| 17 | 0 | 22.57 | -27.54 | 0 | 0 | tilts first |
| 18 | 0 | -22.05 | 46.66 | 0 | 0 | decenter first |
| 20 | 0 | 22.05 | -46.66 | 0 | 0 | tilts first |
| 21 | 0 | -27.85 | 90.00 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half height of the picture, x of the chief ray | position 1, field (26.3, 0) | 2.4 | mm | 0.05 | printed | image size and vertical semifield in the head of the table |
| y1 | half width of the picture, half the distance between the y of the two chief rays | position 1, fields (0, 20.3) and (0, -20.3) | 1.8 | mm | 0.15 | printed | image size and horizontal semifield in the head of the table |
| x2 | half height of the picture, x of the chief ray | position 2, field (18.2, 0) | 2.4 | mm | 0.05 | printed | image size and vertical semifield in the head of the table |
| y2 | half width of the picture, half the distance between the y of the two chief rays | position 2, fields (0, 13.9) and (0, -13.9) | 1.8 | mm | 0.15 | printed | image size and horizontal semifield in the head of the table |
| x3 | half height of the picture, x of the chief ray | position 3, field (9.3, 0) | 2.4 | mm | 0.05 | printed | image size and vertical semifield in the head of the table |
| y3 | half width of the picture, half the distance between the y of the two chief rays | position 3, fields (0, 7.0) and (0, -7.0) | 1.8 | mm | 0.15 | printed | image size and horizontal semifield in the head of the table |

## Printed but not compared

- Plots of the blur in FIG. 7 to 9. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.015, 0.017 and 0.024 mm RMS in the three
  positions, on a picture of 4.8 x 3.6 mm.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- The equation is printed twice in the patent. Before embodiment 1 the first term of the bracket at
  x² reads "4 a cos t", before embodiment 6 it reads "4 a b cos² t". The second one is right: with a
  = b and t = 0 it gives a sphere with the radius a.
- Surface 16: a is printed -1.33671e+01 and is read as -1.38671e+01. With the printed number the
  pictures are out of focus, by 0.06 to 0.22 mm RMS. A free fit gives -1.385e+01.
- The movement of the two lens groups is printed with the wrong sign: Y(M) = Y(W) - 6.39 and so on.
  The table of the distances D shows that the groups move towards the block when Y grows, so + is
  used: d follows the printed distances D9, D19 and D28.
- The part after the block runs along -Y of the patent. It has its own axis here, so its thicknesses
  are the printed distances.
