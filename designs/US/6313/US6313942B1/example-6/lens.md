# Folded zoom lens with 15 freeform mirrors, 2.8x, 52 to 18 deg

- lens: US6313942B1/example-6
- source: US6313942B1
- example: numerical example 6
- type: zoom lens
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A thin zoom lens for a small video camera, by Canon, from the patent "Small-sized variable
magnification optical system". The light goes in a zigzag between freeform mirrors, so the whole
zoom is flat. All mirrors are hollow, in air. The stop and a positive lens come first, and there are
two more lenses between the three groups of 5 mirrors. The groups move along the direction of the
incoming light, and that zooms the picture. The light makes real pictures inside the lens on its
way.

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
- Stop: surface 1, diameter 1.40 in position 1; the table has the others.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26), (0, -26), (20, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 71, plane.

| position | stop diameter | d24 | d39 | d45 | d60 |
|---|---|---|---|---|---|
| 1 | 1.40 | -19.43 | 14.43 | 8.89 | -12 |
| 2 | 2.00 | -15.69 | 10.69 | 12.3 | -15.41 |
| 3 | 2.80 | -11.61 | 6.61 | 20.89 | -24 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps in Z between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (13.6, 0), (0, 18) and (6.9, 0), (0, 9.2).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | air | stop |
| 2 | sphere | infinity | 8 | 1.58312 / 59.37 |  |
| 3 | sphere | -10.000 | 6 | air |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | -4.5 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 9 | coordinate break |  | 7.79 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | -8.08 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 15 | coordinate break |  | 4.5 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 18 | coordinate break |  | -12 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | -50.000 | 0 | 1.76181 / 26.51 | surface 9 in the patent |
| 21 | coordinate break |  | -1 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | 36.000 | 0 | air | surface 10 in the patent |
| 24 | coordinate break |  | d24 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | mirror | surface 11 in the patent |
| 27 | coordinate break |  | 5.5 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | infinity | 0 | mirror | surface 12 in the patent |
| 30 | coordinate break |  | -9.53 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 0 | mirror | surface 13 in the patent |
| 33 | coordinate break |  | 9.53 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | XY polynomial | infinity | 0 | mirror | surface 14 in the patent |
| 36 | coordinate break |  | -5.5 |  |  |
| 37 | coordinate break |  | 0 |  |  |
| 38 | XY polynomial | infinity | 0 | mirror | surface 15 in the patent |
| 39 | coordinate break |  | d39 |  |  |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | -70.000 | 0 | 1.51633 / 64.15 | surface 16 in the patent |
| 42 | coordinate break |  | 0.7 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | sphere | 70.000 | 0 | air | surface 17 in the patent |
| 45 | coordinate break |  | d45 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | XY polynomial | infinity | 0 | mirror | surface 18 in the patent |
| 48 | coordinate break |  | -5.5 |  |  |
| 49 | coordinate break |  | 0 |  |  |
| 50 | XY polynomial | infinity | 0 | mirror | surface 19 in the patent |
| 51 | coordinate break |  | 9.52 |  |  |
| 52 | coordinate break |  | 0 |  |  |
| 53 | XY polynomial | infinity | 0 | mirror | surface 20 in the patent |
| 54 | coordinate break |  | -9.52 |  |  |
| 55 | coordinate break |  | 0 |  |  |
| 56 | XY polynomial | infinity | 0 | mirror | surface 21 in the patent |
| 57 | coordinate break |  | 5.5 |  |  |
| 58 | coordinate break |  | 0 |  |  |
| 59 | XY polynomial | infinity | 0 | mirror | surface 22 in the patent |
| 60 | coordinate break |  | d60 |  |  |
| 61 | coordinate break |  | 0 |  |  |
| 62 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 23 in the patent |
| 63 | coordinate break |  | -4 |  |  |
| 64 | coordinate break |  | 0 |  |  |
| 65 | sphere | infinity | 0 | air | surface 24 in the patent |
| 66 | coordinate break |  | -2 |  |  |
| 67 | coordinate break |  | 0 |  |  |
| 68 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 25 in the patent |
| 69 | coordinate break |  | -0.8 |  |  |
| 70 | coordinate break |  | 0 |  |  |
| 71 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 26 | surface 29 | surface 32 | surface 35 | surface 38 | surface 47 | surface 50 | surface 53 | surface 56 | surface 59 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -3.33716e-02 | -4.83586e-02 | -3.78820e-02 | -3.61203e-02 | -3.80000e-02 | 3.21256e-02 | 1.74256e-02 | 3.81521e-02 | -2.74990e-02 | 2.51656e-02 | -1.33934e-02 | -1.69071e-02 | -2.12277e-02 | -2.80526e-02 | -1.81685e-02 |
| x^0 y^2 | -2.57907e-02 | -4.07727e-03 | -2.32622e-02 | -4.49711e-03 | -2.27068e-02 | 2.23034e-02 | 4.47467e-03 | 1.15968e-02 | 2.46824e-03 | 1.61390e-02 | -1.64464e-02 | -8.21811e-03 | -1.86035e-02 | -9.99210e-03 | -1.65231e-02 |
| x^2 y^1 | -6.43446e-05 | -1.08808e-03 | 2.06307e-04 | 2.06233e-03 | -4.79760e-04 | 2.65078e-05 | -2.73590e-03 | 3.36024e-04 | -1.86558e-03 | 6.61330e-05 | -4.52421e-04 | 2.62997e-04 | 2.65234e-04 | 1.56578e-03 | -1.95699e-04 |
| x^0 y^3 | -4.87309e-05 | -3.29050e-04 | -1.21446e-05 | 1.30552e-04 | 5.79085e-06 | 2.42570e-05 | -2.20245e-04 | 1.48813e-04 | 4.17008e-05 | 9.88747e-05 | 1.55688e-04 | 4.30452e-05 | -1.09892e-04 | -1.56705e-04 | -6.45758e-05 |
| x^4 y^0 | -3.54539e-05 | 3.96524e-04 | -6.10911e-05 | -2.55054e-04 | -1.22588e-05 | 4.21383e-05 | 1.29696e-04 | 5.08874e-05 | 1.17941e-04 | 4.30022e-06 | 1.18921e-05 | 4.52979e-05 | -9.75780e-06 | -1.34152e-04 | -3.67285e-05 |
| x^2 y^2 | -6.87550e-05 | -1.42016e-04 | -7.12505e-05 | -4.25831e-04 | -4.20210e-05 | 5.20198e-05 | 1.63565e-04 | 6.99720e-05 | -4.34716e-05 | 8.53843e-05 | -2.79819e-05 | 5.55031e-05 | -3.05974e-05 | -1.62275e-04 | -1.00370e-05 |
| x^0 y^4 | -5.55902e-06 | -7.42806e-05 | -2.33997e-05 | -7.29751e-05 | -2.60268e-05 | 1.57855e-05 | 1.90374e-05 | 2.46826e-05 | 6.61747e-06 | 1.20942e-05 | 1.63771e-05 | 4.90960e-05 | -2.09254e-05 | -4.35488e-05 | -5.30753e-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0.00 | -30.00 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 30.00 | 0 | 0 | tilts first |
| 7 | 0 | -7.79 | -15.00 | 0 | 0 | decenter first |
| 9 | 0 | 7.79 | 15.00 | 0 | 0 | tilts first |
| 10 | 0 | -12.29 | 2.00 | 0 | 0 | decenter first |
| 12 | 0 | 12.29 | -2.00 | 0 | 0 | tilts first |
| 13 | 0 | -16.24 | 17.00 | 0 | 0 | decenter first |
| 15 | 0 | 16.24 | -17.00 | 0 | 0 | tilts first |
| 16 | 0 | -24.03 | 30.00 | 0 | 0 | decenter first |
| 18 | 0 | 24.03 | -30.00 | 0 | 0 | tilts first |
| 19 | 0 | -24.03 | 0 | 0 | 0 | decenter first |
| 21 | 0 | 24.03 | 0 | 0 | 0 | tilts first |
| 22 | 0 | -24.03 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 24.03 | 0 | 0 | 0 | tilts first |
| 25 | 0 | -24.03 | 30.00 | 0 | 0 | decenter first |
| 27 | 0 | 24.03 | -30.00 | 0 | 0 | tilts first |
| 28 | 0 | -33.56 | 15.00 | 0 | 0 | decenter first |
| 30 | 0 | 33.56 | -15.00 | 0 | 0 | tilts first |
| 31 | 0 | -39.06 | 0 | 0 | 0 | decenter first |
| 33 | 0 | 39.06 | 0 | 0 | 0 | tilts first |
| 34 | 0 | -44.56 | -15.00 | 0 | 0 | decenter first |
| 36 | 0 | 44.56 | 15.00 | 0 | 0 | tilts first |
| 37 | 0 | -54.09 | -30.00 | 0 | 0 | decenter first |
| 39 | 0 | 54.09 | 30.00 | 0 | 0 | tilts first |
| 40 | 0 | -54.09 | 0 | 0 | 0 | decenter first |
| 42 | 0 | 54.09 | 0 | 0 | 0 | tilts first |
| 43 | 0 | -54.09 | 0 | 0 | 0 | decenter first |
| 45 | 0 | 54.09 | 0 | 0 | 0 | tilts first |
| 46 | 0 | -54.09 | -30.00 | 0 | 0 | decenter first |
| 48 | 0 | 54.09 | 30.00 | 0 | 0 | tilts first |
| 49 | 0 | -63.61 | -15.00 | 0 | 0 | decenter first |
| 51 | 0 | 63.61 | 15.00 | 0 | 0 | tilts first |
| 52 | 0 | -69.11 | 0 | 0 | 0 | decenter first |
| 54 | 0 | 69.11 | 0 | 0 | 0 | tilts first |
| 55 | 0 | -74.61 | 15.00 | 0 | 0 | decenter first |
| 57 | 0 | 74.61 | -15.00 | 0 | 0 | tilts first |
| 58 | 0 | -84.14 | 30.00 | 0 | 0 | decenter first |
| 60 | 0 | 84.14 | -30.00 | 0 | 0 | tilts first |
| 61 | 0 | -84.14 | 0 | 0 | 0 | decenter first |
| 63 | 0 | 84.14 | 0 | 0 | 0 | tilts first |
| 64 | 0 | -84.14 | 0 | 0 | 0 | decenter first |
| 66 | 0 | 84.14 | 0 | 0 | 0 | tilts first |
| 67 | 0 | -84.14 | 0 | 0 | 0 | decenter first |
| 69 | 0 | 84.14 | 0 | 0 | 0 | tilts first |
| 70 | 0 | -84.14 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half height of the picture, x of the chief ray | position 1, field (20, 0) | 1.8 | mm | 0.1 | printed | image size 4.8 x 3.6 mm in the head of the table |
| y1 | half width of the picture, half the distance between the y of the two chief rays | position 1, fields (0, 26) and (0, -26) | 2.4 | mm | 0.1 | printed | image size 4.8 x 3.6 mm in the head of the table |
| x2 | half height of the picture, x of the chief ray | position 2, field (13.6, 0) | 1.8 | mm | 0.1 | printed | image size 4.8 x 3.6 mm in the head of the table |
| y2 | half width of the picture, half the distance between the y of the two chief rays | position 2, fields (0, 18) and (0, -18) | 2.4 | mm | 0.1 | printed | image size 4.8 x 3.6 mm in the head of the table |
| x3 | half height of the picture, x of the chief ray | position 3, field (6.9, 0) | 1.8 | mm | 0.1 | printed | image size 4.8 x 3.6 mm in the head of the table |
| y3 | half width of the picture, half the distance between the y of the two chief rays | position 3, fields (0, 9.2) and (0, -9.2) | 2.4 | mm | 0.1 | printed | image size 4.8 x 3.6 mm in the head of the table |

## Printed but not compared

- Plots of the blur in FIG. 16 to 18, 22 to 24, 28 to 30, 56 to 58, 62 to 64 and 70 to 72. See the
  PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.064, 0.064 and 0.051 mm RMS in the three
  positions, on a picture 4.8 mm wide.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- The picture is blurred by about 0.05 mm, but the plots in the patent show less than 0.02 mm. So
  one or two numbers in the table must be wrong. They could not be found. The expected value `y3` is
  doubtful for the same reason: the picture is 5 % smaller there.
- Surface 50: x^0 y^4 is printed with a minus sign in this patent and without one in US5999311A. The
  picture is better without, so it has none here.
- The patent says that the surfaces R18 to R27 move, and also that R23 to R27 stand still. Only R18
  to R22 move here. That fits the drawings, and the picture is sharp in all positions.
