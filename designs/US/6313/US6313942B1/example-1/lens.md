# Folded zoom lens with 13 freeform mirrors, 2.8x, 55 to 20 deg

- lens: US6313942B1/example-1
- source: US6313942B1
- example: numerical example 1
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
zoom is flat. A negative lens and the stop come first. Then follow three solid blocks with 4, 4 and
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
- Image: surface 71, plane.

| position | stop diameter | d3 | d19 | d35 | d54 |
|---|---|---|---|---|---|
| 1 | 1.30 | 1 | 3.41 | 3.33 | -1.11 |
| 2 | 1.40 | 2.28 | 2.13 | 4.47 | -2.25 |
| 3 | 2.00 | 3.67 | 0.74 | 8.73 | -6.51 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps in Z between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (14.5, 0), (0, 19) and (7.4, 0), (0, 9.8).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.7 | 1.51633 / 64.15 |  |
| 2 | sphere | 10.000 | 1.33 | air |  |
| 3 | sphere | infinity | d3 | air | stop |
| 4 | sphere | 10.000 | 6 | 1.49171 / 57.40 |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | -4 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 7.6 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 13 | coordinate break |  | -4 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 16 | coordinate break |  | 10 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -11.861 | 0 | air | surface 9 in the patent |
| 19 | coordinate break |  | d19 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0 | 1.49171 / 57.40 | surface 10 in the patent |
| 22 | coordinate break |  | 6 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 0 | mirror | surface 11 in the patent |
| 25 | coordinate break |  | -4 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | 0 | mirror | surface 12 in the patent |
| 28 | coordinate break |  | 7.6 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 0 | mirror | surface 13 in the patent |
| 31 | coordinate break |  | -4 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | infinity | 0 | mirror | surface 14 in the patent |
| 34 | coordinate break |  | 6 |  |  |
| 35 | sphere | 12.685 | d35 | air | surface 15 in the patent |
| 36 | sphere | -14.922 | 6 | 1.49171 / 57.40 | surface 16 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | XY polynomial | infinity | 0 | mirror | surface 17 in the patent |
| 39 | coordinate break |  | -4 |  |  |
| 40 | coordinate break |  | 0 |  |  |
| 41 | XY polynomial | infinity | 0 | mirror | surface 18 in the patent |
| 42 | coordinate break |  | 6.93 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | XY polynomial | infinity | 0 | mirror | surface 19 in the patent |
| 45 | coordinate break |  | -6.93 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | XY polynomial | infinity | 0 | mirror | surface 20 in the patent |
| 48 | coordinate break |  | 4 |  |  |
| 49 | coordinate break |  | 0 |  |  |
| 50 | XY polynomial | infinity | 0 | mirror | surface 21 in the patent |
| 51 | coordinate break |  | -6 |  |  |
| 52 | coordinate break |  | 0 |  |  |
| 53 | sphere | infinity | 0 | air | surface 22 in the patent |
| 54 | coordinate break |  | d54 |  |  |
| 55 | coordinate break |  | 0 |  |  |
| 56 | sphere | infinity | 0 | 1.51400 / 70.00 | surface 23 in the patent |
| 57 | coordinate break |  | -2.08 |  |  |
| 58 | coordinate break |  | 0 |  |  |
| 59 | sphere | infinity | 0 | 1.52000 / 74.00 | surface 24 in the patent |
| 60 | coordinate break |  | -1.6 |  |  |
| 61 | coordinate break |  | 0 |  |  |
| 62 | sphere | infinity | 0 | air | surface 25 in the patent |
| 63 | coordinate break |  | -1 |  |  |
| 64 | coordinate break |  | 0 |  |  |
| 65 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 26 in the patent |
| 66 | coordinate break |  | -0.8 |  |  |
| 67 | coordinate break |  | 0 |  |  |
| 68 | sphere | infinity | 0 | air | surface 27 in the patent |
| 69 | coordinate break |  | -0.91 |  |  |
| 70 | coordinate break |  | 0 |  |  |
| 71 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 15 | surface 24 | surface 27 | surface 30 | surface 33 | surface 38 | surface 41 | surface 44 | surface 47 | surface 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -8.41274e-02 | 4.34750e-02 | -2.27382e-02 | 2.18880e-02 | -4.64999e-02 | 2.83473e-02 | 1.09453e-03 | 4.06364e-02 | -1.49820e-02 | 1.07759e-02 | -2.64590e-02 | -2.36411e-02 | -2.99524e-02 |
| x^0 y^2 | -1.65555e-02 | 2.82163e-02 | -2.42076e-02 | 4.99288e-02 | -2.95501e-02 | 1.08367e-02 | -2.00837e-03 | 3.49622e-02 | -2.96485e-02 | -1.30697e-02 | -2.46857e-02 | -1.16345e-02 | -1.62057e-02 |
| x^2 y^1 | 1.62616e-03 | 4.23580e-03 | -3.94882e-03 | 1.03926e-04 | -1.56787e-03 | 4.61247e-03 | 1.80481e-02 | -4.35486e-04 | 1.73005e-03 | -4.38486e-04 | 2.28021e-03 | -1.68595e-03 | 9.01456e-04 |
| x^0 y^3 | 6.41210e-04 | -8.94216e-04 | -8.96687e-06 | -1.42024e-04 | -2.10262e-04 | -2.31601e-05 | 3.22996e-04 | -2.73508e-04 | -6.10223e-04 | -1.85268e-03 | -2.12109e-04 | -3.60785e-04 | -3.74880e-04 |
| x^4 y^0 | -6.43577e-04 | -9.32251e-05 | -2.34035e-06 | -2.67713e-06 | -1.28737e-04 | 1.27232e-03 | -2.12165e-03 | 1.00004e-04 | 2.11087e-04 | 1.49662e-04 | 3.64311e-05 | -7.28477e-04 | 2.44047e-05 |
| x^2 y^2 | -5.23593e-04 | 3.79828e-04 | 4.29189e-04 | 1.05768e-04 | -7.95819e-05 | 3.15656e-05 | -1.84712e-03 | 7.60790e-05 | -2.04680e-04 | 5.82505e-04 | 1.34011e-05 | -2.72511e-04 | -7.11991e-05 |
| x^0 y^4 | -1.02358e-04 | 9.62013e-05 | -1.22983e-04 | 2.94885e-05 | -1.77594e-05 | -1.00779e-04 | -3.43826e-04 | 6.53193e-05 | -1.42283e-05 | -2.73769e-04 | -3.40220e-05 | -4.16485e-05 | 2.18196e-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0.00 | -30.00 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 30.00 | 0 | 0 | tilts first |
| 8 | 0 | -6.93 | -30.00 | 0 | 0 | decenter first |
| 10 | 0 | 6.93 | 30.00 | 0 | 0 | tilts first |
| 11 | 0 | -6.93 | -30.00 | 0 | 0 | decenter first |
| 13 | 0 | 6.93 | 30.00 | 0 | 0 | tilts first |
| 14 | 0 | -13.86 | -30.00 | 0 | 0 | decenter first |
| 16 | 0 | 13.86 | 30.00 | 0 | 0 | tilts first |
| 17 | 0 | -13.86 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 13.86 | 0 | 0 | 0 | tilts first |
| 20 | 0 | -13.86 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 13.86 | 0 | 0 | 0 | tilts first |
| 23 | 0 | -13.86 | 30.00 | 0 | 0 | decenter first |
| 25 | 0 | 13.86 | -30.00 | 0 | 0 | tilts first |
| 26 | 0 | -6.93 | 30.00 | 0 | 0 | decenter first |
| 28 | 0 | 6.93 | -30.00 | 0 | 0 | tilts first |
| 29 | 0 | -6.93 | 30.00 | 0 | 0 | decenter first |
| 31 | 0 | 6.93 | -30.00 | 0 | 0 | tilts first |
| 32 | 0 | 0.00 | 30.00 | 0 | 0 | decenter first |
| 34 | 0 | 0 | -30.00 | 0 | 0 | tilts first |
| 37 | 0 | 0.00 | -30.00 | 0 | 0 | decenter first |
| 39 | 0 | 0 | 30.00 | 0 | 0 | tilts first |
| 40 | 0 | -6.93 | -15.00 | 0 | 0 | decenter first |
| 42 | 0 | 6.93 | 15.00 | 0 | 0 | tilts first |
| 43 | 0 | -10.93 | 0 | 0 | 0 | decenter first |
| 45 | 0 | 10.93 | 0 | 0 | 0 | tilts first |
| 46 | 0 | -14.93 | 15.00 | 0 | 0 | decenter first |
| 48 | 0 | 14.93 | -15.00 | 0 | 0 | tilts first |
| 49 | 0 | -21.86 | 30.00 | 0 | 0 | decenter first |
| 51 | 0 | 21.86 | -30.00 | 0 | 0 | tilts first |
| 52 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 54 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 55 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 57 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 58 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 60 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 61 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 63 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 64 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 66 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 67 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 69 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 70 | 0 | -21.86 | 0 | 0 | 0 | decenter first |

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
  tracer. At 0.7 of the field the picture is sharp to 0.007, 0.005 and 0.008 mm RMS in the three
  positions, on a picture 3.76 mm wide.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
