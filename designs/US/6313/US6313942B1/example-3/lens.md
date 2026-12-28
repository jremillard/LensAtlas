# Folded zoom lens with 15 freeform mirrors, 2.8x, 52 to 18 deg

- lens: US6313942B1/example-3
- source: US6313942B1
- example: numerical example 3
- type: zoom lens
- elements: 4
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
zoom is flat. A negative lens and the stop come first. Then follow three solid blocks with 5 mirrors
inside each. The groups move along the direction of the incoming light, and that zooms the picture.
The light makes real pictures inside the lens on its way.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 26), (0, -26), (20, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 81, plane.

| position | stop diameter | d3 | d22 | d43 | d64 |
|---|---|---|---|---|---|
| 1 | 1.30 | 4.18 | -4.78 | 4.35 | -2.42 |
| 2 | 1.60 | 2.65 | -3.25 | 5.46 | -3.53 |
| 3 | 2.40 | 0.46 | -1.06 | 9.72 | -7.79 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps in Z between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (13.6, 0), (0, 18) and (6.9, 0), (0, 9.2).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.49700 / 81.61 |  |
| 2 | sphere | 10.000 | 3 | air |  |
| 3 | sphere | infinity | d3 | air | stop |
| 4 | sphere | 10.000 | 6 | 1.58312 / 59.37 |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | -4 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 6.93 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 13 | coordinate break |  | -6.93 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 16 | coordinate break |  | 4 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 9 in the patent |
| 19 | coordinate break |  | -12 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | 6.000 | 0 | air | surface 10 in the patent |
| 22 | coordinate break |  | d22 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | 30.000 | 0 | 1.58312 / 59.37 | surface 11 in the patent |
| 25 | coordinate break |  | -5 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | 0 | mirror | surface 12 in the patent |
| 28 | coordinate break |  | 4 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 0 | mirror | surface 13 in the patent |
| 31 | coordinate break |  | -6.92 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | infinity | 0 | mirror | surface 14 in the patent |
| 34 | coordinate break |  | 6.92 |  |  |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 0 | mirror | surface 15 in the patent |
| 37 | coordinate break |  | -4 |  |  |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | infinity | 0 | mirror | surface 16 in the patent |
| 40 | coordinate break |  | 6 |  |  |
| 41 | coordinate break |  | 0 |  |  |
| 42 | sphere | 16.000 | 0 | air | surface 17 in the patent |
| 43 | coordinate break |  | d43 |  |  |
| 44 | coordinate break |  | 0 |  |  |
| 45 | sphere | -16.000 | 0 | 1.58312 / 59.37 | surface 18 in the patent |
| 46 | coordinate break |  | 6 |  |  |
| 47 | coordinate break |  | 0 |  |  |
| 48 | XY polynomial | infinity | 0 | mirror | surface 19 in the patent |
| 49 | coordinate break |  | -4 |  |  |
| 50 | coordinate break |  | 0 |  |  |
| 51 | XY polynomial | infinity | 0 | mirror | surface 20 in the patent |
| 52 | coordinate break |  | 6.93 |  |  |
| 53 | coordinate break |  | 0 |  |  |
| 54 | XY polynomial | infinity | 0 | mirror | surface 21 in the patent |
| 55 | coordinate break |  | -6.93 |  |  |
| 56 | coordinate break |  | 0 |  |  |
| 57 | XY polynomial | infinity | 0 | mirror | surface 22 in the patent |
| 58 | coordinate break |  | 4 |  |  |
| 59 | coordinate break |  | 0 |  |  |
| 60 | XY polynomial | infinity | 0 | mirror | surface 23 in the patent |
| 61 | coordinate break |  | -6 |  |  |
| 62 | coordinate break |  | 0 |  |  |
| 63 | sphere | infinity | 0 | air | surface 24 in the patent |
| 64 | coordinate break |  | d64 |  |  |
| 65 | coordinate break |  | 0 |  |  |
| 66 | sphere | infinity | 0 | 1.51400 / 70.00 | surface 25 in the patent |
| 67 | coordinate break |  | -2.08 |  |  |
| 68 | coordinate break |  | 0 |  |  |
| 69 | sphere | infinity | 0 | 1.52000 / 74.00 | surface 26 in the patent |
| 70 | coordinate break |  | -1.6 |  |  |
| 71 | coordinate break |  | 0 |  |  |
| 72 | sphere | infinity | 0 | air | surface 27 in the patent |
| 73 | coordinate break |  | -1 |  |  |
| 74 | coordinate break |  | 0 |  |  |
| 75 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 28 in the patent |
| 76 | coordinate break |  | -0.8 |  |  |
| 77 | coordinate break |  | 0 |  |  |
| 78 | sphere | infinity | 0 | air | surface 29 in the patent |
| 79 | coordinate break |  | -0.91 |  |  |
| 80 | coordinate break |  | 0 |  |  |
| 81 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 15 | surface 18 | surface 27 | surface 30 | surface 33 | surface 36 | surface 39 | surface 48 | surface 51 | surface 54 | surface 57 | surface 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -3.38475e-02 | -3.29802e-02 | -4.00638e-02 | -3.41563e-03 | -4.88968e-02 | 4.15702e-02 | 1.25782e-02 | 4.67700e-02 | 3.51310e-03 | 2.24423e-02 | -3.24017e-02 | -6.17797e-02 | -3.42028e-02 | -3.63620e-02 | -3.11135e-02 |
| x^0 y^2 | -2.76771e-02 | -1.33887e-02 | -2.76384e-02 | -6.69839e-04 | -3.02725e-02 | 3.15601e-02 | 2.52923e-04 | 2.53658e-02 | -1.44253e-03 | 1.82845e-02 | -2.31259e-02 | -2.33043e-02 | -2.89424e-02 | -2.14031e-02 | -2.18555e-02 |
| x^2 y^1 | 1.27014e-03 | -1.56119e-02 | 1.38350e-04 | 2.45641e-03 | 6.32978e-04 | 7.07101e-04 | -1.12824e-02 | 3.83906e-03 | -8.16892e-04 | 1.54839e-03 | 5.79554e-04 | 8.01837e-03 | -2.41487e-04 | -9.02231e-04 | -1.08499e-04 |
| x^0 y^3 | 8.72588e-05 | -4.34730e-04 | -4.21455e-04 | 1.64573e-04 | 2.65523e-04 | 1.14258e-04 | 5.54522e-04 | -7.25493e-04 | -3.30632e-04 | -1.24310e-04 | 2.36012e-04 | 6.98278e-04 | -7.45218e-05 | -1.52231e-03 | -1.02866e-04 |
| x^4 y^0 | 1.95838e-04 | 3.54554e-03 | -1.32135e-04 | -6.79401e-04 | -1.26186e-04 | 9.20123e-05 | -2.60477e-04 | 1.88707e-04 | 3.13600e-04 | 8.03684e-05 | -8.56820e-05 | -3.96353e-03 | -7.80549e-05 | -3.56618e-04 | -4.75047e-05 |
| x^2 y^2 | 2.88418e-06 | 1.13638e-04 | -3.26960e-05 | -2.12330e-04 | 1.36494e-04 | 7.32145e-05 | -3.835520e-04 | 9.40586e-05 | -1.02950e-04 | 1.05157e-04 | -6.03475e-05 | -1.91837e-04 | -1.45880e-04 | -2.01910e-04 | -3.44400e-05 |
| x^0 y^4 | 9.91343e-05 | -3.34908e-04 | -6.85970e-05 | -5.36361e-05 | -1.32703e-04 | 1.34163e-05 | 4.04731e-05 | -1.17824e-04 | 7.74891e-06 | 4.33331e-05 | -1.77382e-05 | 1.59521e-04 | -3.79400e-06 | -2.27125e-04 | -2.44313e-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0.00 | -30.00 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 30.00 | 0 | 0 | tilts first |
| 8 | 0 | -6.93 | -15.00 | 0 | 0 | decenter first |
| 10 | 0 | 6.93 | 15.00 | 0 | 0 | tilts first |
| 11 | 0 | -10.93 | 0 | 0 | 0 | decenter first |
| 13 | 0 | 10.93 | 0 | 0 | 0 | tilts first |
| 14 | 0 | -14.93 | 15.00 | 0 | 0 | decenter first |
| 16 | 0 | 14.93 | -15.00 | 0 | 0 | tilts first |
| 17 | 0 | -21.86 | 30.00 | 0 | 0 | decenter first |
| 19 | 0 | 21.86 | -30.00 | 0 | 0 | tilts first |
| 20 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 23 | 0 | -21.86 | 0 | 0 | 0 | decenter first |
| 25 | 0 | 21.86 | 0 | 0 | 0 | tilts first |
| 26 | 0 | -21.86 | 30.00 | 0 | 0 | decenter first |
| 28 | 0 | 21.86 | -30.00 | 0 | 0 | tilts first |
| 29 | 0 | -28.78 | 15.00 | 0 | 0 | decenter first |
| 31 | 0 | 28.78 | -15.00 | 0 | 0 | tilts first |
| 32 | 0 | -32.78 | 0 | 0 | 0 | decenter first |
| 34 | 0 | 32.78 | 0 | 0 | 0 | tilts first |
| 35 | 0 | -36.78 | -15.00 | 0 | 0 | decenter first |
| 37 | 0 | 36.78 | 15.00 | 0 | 0 | tilts first |
| 38 | 0 | -43.71 | -30.00 | 0 | 0 | decenter first |
| 40 | 0 | 43.71 | 30.00 | 0 | 0 | tilts first |
| 41 | 0 | -43.71 | 0 | 0 | 0 | decenter first |
| 43 | 0 | 43.71 | 0 | 0 | 0 | tilts first |
| 44 | 0 | -43.71 | 0 | 0 | 0 | decenter first |
| 46 | 0 | 43.71 | 0 | 0 | 0 | tilts first |
| 47 | 0 | -43.71 | -30.00 | 0 | 0 | decenter first |
| 49 | 0 | 43.71 | 30.00 | 0 | 0 | tilts first |
| 50 | 0 | -50.64 | -15.00 | 0 | 0 | decenter first |
| 52 | 0 | 50.64 | 15.00 | 0 | 0 | tilts first |
| 53 | 0 | -54.64 | 0 | 0 | 0 | decenter first |
| 55 | 0 | 54.64 | 0 | 0 | 0 | tilts first |
| 56 | 0 | -58.64 | 15.00 | 0 | 0 | decenter first |
| 58 | 0 | 58.64 | -15.00 | 0 | 0 | tilts first |
| 59 | 0 | -65.57 | 30.00 | 0 | 0 | decenter first |
| 61 | 0 | 65.57 | -30.00 | 0 | 0 | tilts first |
| 62 | 0 | -65.57 | 0 | 0 | 0 | decenter first |
| 64 | 0 | 65.57 | 0 | 0 | 0 | tilts first |
| 65 | 0 | -65.57 | 0 | 0 | 0 | decenter first |
| 67 | 0 | 65.57 | 0 | 0 | 0 | tilts first |
| 68 | 0 | -65.57 | 0 | 0 | 0 | decenter first |
| 70 | 0 | 65.57 | 0 | 0 | 0 | tilts first |
| 71 | 0 | -65.57 | 0 | 0 | 0 | decenter first |
| 73 | 0 | 65.57 | 0 | 0 | 0 | tilts first |
| 74 | 0 | -65.57 | 0 | 0 | 0 | decenter first |
| 76 | 0 | 65.57 | 0 | 0 | 0 | tilts first |
| 77 | 0 | -65.57 | 0 | 0 | 0 | decenter first |
| 79 | 0 | 65.57 | 0 | 0 | 0 | tilts first |
| 80 | 0 | -65.57 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half height of the picture, x of the chief ray | position 1, field (20, 0) | 1.41 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| y1 | half width of the picture, half the distance between the y of the two chief rays | position 1, fields (0, 26) and (0, -26) | 1.88 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| x2 | half height of the picture, x of the chief ray | position 2, field (13.6, 0) | 1.41 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| y2 | half width of the picture, half the distance between the y of the two chief rays | position 2, fields (0, 18) and (0, -18) | 1.88 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| x3 | half height of the picture, x of the chief ray | position 3, field (6.9, 0) | 1.41 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |
| y3 | half width of the picture, half the distance between the y of the two chief rays | position 3, fields (0, 9.2) and (0, -9.2) | 1.88 | mm | 0.1 | printed | text of the example: image size 3.76 x 2.82 mm |

## Printed but not compared

- Plots of the blur in FIG. 16 to 18, 22 to 24, 28 to 30, 56 to 58, 62 to 64 and 70 to 72. See the
  PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At 0.7 of the field the picture is sharp to 0.007, 0.007 and 0.006 mm RMS in the three
  positions, on a picture 3.76 mm wide.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- Surface 30: C21 is printed 1.12824e-02, without a minus sign, and is used with one. With the
  printed sign the picture is blurred by 0.13 to 0.24 mm. A free fit gives -1.12809e-02. No other
  single number can make the picture sharp.
