# Folded zoom lens with 15 freeform mirrors, 2.8x, 52 to 18 deg

- lens: US6313942B1/example-5
- source: US6313942B1
- example: numerical example 5
- type: zoom lens
- elements: 5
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
zoom is flat. A lens and the stop come first. Then follow three solid blocks with 5 mirrors inside
each, and a field lens is cemented to the first block. The groups move along the direction of the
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
- Stop: surface 3, diameter 1.40 in position 1; the table has the others.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26), (0, -26), (20, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 84, plane.

| position | stop diameter | d25 | d46 | d67 |
|---|---|---|---|---|
| 1 | 1.40 | -7.14 | 4.79 | -1.34 |
| 2 | 2.00 | -4.84 | 4.67 | -3.52 |
| 3 | 2.80 | -2.37 | 8.63 | -9.95 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are the steps in Z between two surfaces, worked out from the places Z that the patent prints for each position. Their numbers are those of the rows in the table below. For the other positions use the fields (13.6, 0), (0, 18) and (6.9, 0), (0, 9.2).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.49700 / 81.61 |  |
| 2 | sphere | 10.000 | 3 | air |  |
| 3 | sphere | infinity | 2 | air | stop |
| 4 | sphere | 10.000 | 13 | 1.58312 / 59.37 |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | -3.37 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 7.79 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 13 | coordinate break |  | -7.79 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 16 | coordinate break |  | 4.5 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 9 in the patent |
| 19 | coordinate break |  | -12 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | -8.400 | 0 | 1.76181 / 26.51 | surface 10 in the patent |
| 22 | coordinate break |  | -2 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | 43.931 | 0 | air | surface 11 in the patent |
| 25 | coordinate break |  | d25 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 10.000 | 0 | 1.58312 / 59.37 | surface 12 in the patent |
| 28 | coordinate break |  | -7 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 0 | mirror | surface 13 in the patent |
| 31 | coordinate break |  | 4.38 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | infinity | 0 | mirror | surface 14 in the patent |
| 34 | coordinate break |  | -8.48 |  |  |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 0 | mirror | surface 15 in the patent |
| 37 | coordinate break |  | 8.48 |  |  |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | infinity | 0 | mirror | surface 16 in the patent |
| 40 | coordinate break |  | -4.38 |  |  |
| 41 | coordinate break |  | 0 |  |  |
| 42 | XY polynomial | infinity | 0 | mirror | surface 17 in the patent |
| 43 | coordinate break |  | 7 |  |  |
| 44 | coordinate break |  | 0 |  |  |
| 45 | sphere | 10.577 | 0 | air | surface 18 in the patent |
| 46 | coordinate break |  | d46 |  |  |
| 47 | coordinate break |  | 0 |  |  |
| 48 | sphere | infinity | 0 | 1.58312 / 59.37 | surface 19 in the patent |
| 49 | coordinate break |  | 8 |  |  |
| 50 | coordinate break |  | 0 |  |  |
| 51 | XY polynomial | infinity | 0 | mirror | surface 20 in the patent |
| 52 | coordinate break |  | -5 |  |  |
| 53 | coordinate break |  | 0 |  |  |
| 54 | XY polynomial | infinity | 0 | mirror | surface 21 in the patent |
| 55 | coordinate break |  | 8.66 |  |  |
| 56 | coordinate break |  | 0 |  |  |
| 57 | XY polynomial | infinity | 0 | mirror | surface 22 in the patent |
| 58 | coordinate break |  | -8.66 |  |  |
| 59 | coordinate break |  | 0 |  |  |
| 60 | XY polynomial | infinity | 0 | mirror | surface 23 in the patent |
| 61 | coordinate break |  | 5 |  |  |
| 62 | coordinate break |  | 0 |  |  |
| 63 | XY polynomial | infinity | 0 | mirror | surface 24 in the patent |
| 64 | coordinate break |  | -7 |  |  |
| 65 | coordinate break |  | 0 |  |  |
| 66 | sphere | infinity | 0 | air | surface 25 in the patent |
| 67 | coordinate break |  | d67 |  |  |
| 68 | coordinate break |  | 0 |  |  |
| 69 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 26 in the patent |
| 70 | coordinate break |  | -1.8 |  |  |
| 71 | coordinate break |  | 0 |  |  |
| 72 | sphere | infinity | 0 | air | surface 27 in the patent |
| 73 | coordinate break |  | 0 |  |  |
| 74 | coordinate break |  | 0 |  |  |
| 75 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 28 in the patent |
| 76 | coordinate break |  | -2.2 |  |  |
| 77 | coordinate break |  | 0 |  |  |
| 78 | sphere | infinity | 0 | air | surface 29 in the patent |
| 79 | coordinate break |  | -9 |  |  |
| 80 | coordinate break |  | 0 |  |  |
| 81 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 30 in the patent |
| 82 | coordinate break |  | -0.8 |  |  |
| 83 | coordinate break |  | 0 |  |  |
| 84 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 15 | surface 18 | surface 30 | surface 33 | surface 36 | surface 39 | surface 42 | surface 51 | surface 54 | surface 57 | surface 60 | surface 63 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -3.34457e-02 | -3.97258e-02 | -4.40194e-02 | -4.59243e-02 | -3.92180e-02 | 3.64057e-02 | 3.46717e-02 | 3.79592e-02 | 5.37197e-02 | 3.37854e-02 | -2.23970e-02 | -5.01525e-02 | -3.18271e-02 | -4.73700e-02 | -2.42770e-02 |
| x^0 y^2 | -2.72936e-02 | 3.44322e-05 | -2.70082e-02 | -5.33009e-03 | -1.87121e-02 | 2.34150e-02 | -6.97862e-04 | 1.60878e-02 | 3.52434e-03 | 1.99213e-02 | -1.63827e-02 | -1.52735e-02 | -1.86688e-02 | -1.26889e-02 | -1.65129e-02 |
| x^2 y^1 | 1.09608e-04 | -7.55604e-03 | 2.38734e-05 | 5.93561e-03 | 4.46436e-04 | 4.68498e-04 | 4.31674e-03 | -1.38600e-04 | 9.97199e-04 | -3.43089e-04 | 8.53595e-04 | -7.57356e-03 | -3.05799e-04 | -1.34375e-03 | 1.27830e-04 |
| x^0 y^3 | 2.09387e-04 | -1.24585e-03 | -6.33660e-05 | 1.26419e-03 | 4.37501e-04 | 1.02145e-04 | 1.79534e-04 | 2.34613e-04 | -4.89992e-05 | 3.28820e-05 | 2.88869e-04 | 6.27635e-04 | 6.79138e-05 | -1.42598e-04 | -9.19071e-05 |
| x^4 y^0 | -2.30222e-07 | 1.91328e-03 | -8.88770e-05 | -1.44607e-04 | -5.60586e-05 | 6.77913e-05 | 7.90998e-04 | 1.89633e-05 | -7.89179e-04 | 2.48524e-05 | -9.69682e-05 | -1.70684e-03 | -6.11987e-05 | -4.55329e-04 | -1.25140e-05 |
| x^2 y^2 | -8.82752e-05 | -8.79636e-04 | -8.84975e-05 | -2.67759e-04 | -6.31610e-05 | 1.09843e-04 | 5.23135e-04 | -2.05181e-05 | 8.93152e-04 | 5.90309e-05 | -6.00163e-05 | -5.09136e-04 | -1.39814e-04 | -3.13011e-04 | -5.03070e-05 |
| x^0 y^4 | 3.65695e-05 | -2.57973e-04 | -1.64944e-05 | -7.16610e-05 | -4.98868e-05 | 2.92271e-05 | 3.30144e-05 | 4.98729e-06 | 2.31611e-05 | 6.26649e-06 | -1.85852e-06 | 1.68568e-05 | -2.00801e-05 | -5.42168e-05 | -9.52284e-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0.00 | -34.00 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 34.00 | 0 | 0 | tilts first |
| 8 | 0 | -8.34 | -19.00 | 0 | 0 | decenter first |
| 10 | 0 | 8.34 | 19.00 | 0 | 0 | tilts first |
| 11 | 0 | -12.84 | 0 | 0 | 0 | decenter first |
| 13 | 0 | 12.84 | 0 | 0 | 0 | tilts first |
| 14 | 0 | -17.34 | 15.00 | 0 | 0 | decenter first |
| 16 | 0 | 17.34 | -15.00 | 0 | 0 | tilts first |
| 17 | 0 | -25.14 | 30.00 | 0 | 0 | decenter first |
| 19 | 0 | 25.14 | -30.00 | 0 | 0 | tilts first |
| 20 | 0 | -25.14 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 25.14 | 0 | 0 | 0 | tilts first |
| 23 | 0 | -25.14 | 0 | 0 | 0 | decenter first |
| 25 | 0 | 25.14 | 0 | 0 | 0 | tilts first |
| 26 | 0 | -25.14 | 0 | 0 | 0 | decenter first |
| 28 | 0 | 25.14 | 0 | 0 | 0 | tilts first |
| 29 | 0 | -25.14 | 32.00 | 0 | 0 | decenter first |
| 31 | 0 | 25.14 | -32.00 | 0 | 0 | tilts first |
| 32 | 0 | -34.13 | 16.00 | 0 | 0 | decenter first |
| 34 | 0 | 34.13 | -16.00 | 0 | 0 | tilts first |
| 35 | 0 | -39.43 | 0 | 0 | 0 | decenter first |
| 37 | 0 | 39.43 | 0 | 0 | 0 | tilts first |
| 38 | 0 | -44.73 | -16.00 | 0 | 0 | decenter first |
| 40 | 0 | 44.73 | 16.00 | 0 | 0 | tilts first |
| 41 | 0 | -53.71 | -32.00 | 0 | 0 | decenter first |
| 43 | 0 | 53.71 | 32.00 | 0 | 0 | tilts first |
| 44 | 0 | -53.71 | 0 | 0 | 0 | decenter first |
| 46 | 0 | 53.71 | 0 | 0 | 0 | tilts first |
| 47 | 0 | -53.71 | 0 | 0 | 0 | decenter first |
| 49 | 0 | 53.71 | 0 | 0 | 0 | tilts first |
| 50 | 0 | -53.71 | -30.00 | 0 | 0 | decenter first |
| 52 | 0 | 53.71 | 30.00 | 0 | 0 | tilts first |
| 53 | 0 | -62.37 | -15.00 | 0 | 0 | decenter first |
| 55 | 0 | 62.37 | 15.00 | 0 | 0 | tilts first |
| 56 | 0 | -67.37 | 0 | 0 | 0 | decenter first |
| 58 | 0 | 67.37 | 0 | 0 | 0 | tilts first |
| 59 | 0 | -72.37 | 15.00 | 0 | 0 | decenter first |
| 61 | 0 | 72.37 | -15.00 | 0 | 0 | tilts first |
| 62 | 0 | -81.03 | 30.00 | 0 | 0 | decenter first |
| 64 | 0 | 81.03 | -30.00 | 0 | 0 | tilts first |
| 65 | 0 | -81.03 | 0 | 0 | 0 | decenter first |
| 67 | 0 | 81.03 | 0 | 0 | 0 | tilts first |
| 68 | 0 | -81.03 | 0 | 0 | 0 | decenter first |
| 70 | 0 | 81.03 | 0 | 0 | 0 | tilts first |
| 71 | 0 | -81.03 | 0 | 0 | 0 | decenter first |
| 73 | 0 | 81.03 | 0 | 0 | 0 | tilts first |
| 74 | 0 | -81.03 | 0 | 0 | 0 | decenter first |
| 76 | 0 | 81.03 | 0 | 0 | 0 | tilts first |
| 77 | 0 | -81.03 | 0 | 0 | 0 | decenter first |
| 79 | 0 | 81.03 | 0 | 0 | 0 | tilts first |
| 80 | 0 | -81.03 | 0 | 0 | 0 | decenter first |
| 82 | 0 | 81.03 | 0 | 0 | 0 | tilts first |
| 83 | 0 | -81.03 | 0 | 0 | 0 | decenter first |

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
  tracer. At 0.7 of the field the picture is sharp to 0.076, 0.076 and 0.058 mm RMS in the three
  positions, on a picture 4.8 mm wide.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first surface,
  with Z along the light that comes in. So each surface off that axis stands between two coordinate
  breaks, and the second one undoes the first. A thickness is the step in Z to the next surface, and
  is negative where the light has turned back. The patent counts tilts counterclockwise, with z to
  the right and y up. Its sign is reversed here.
- Surface 45: Y is printed -53.17, but all surfaces around it are at -53.71, so -53.71 is used. The
  patent has two rows with the number 10 at the same place: the last face of the first block, and
  the first face of a lens cemented to it. They are one surface here.
- Surface 33: C04 is printed 3.30144e-04 and is read as 3.30144e-05. With the printed number the
  picture is blurred by 0.1 to 0.4 mm.
- With both corrections the blur is still about 0.07 mm, but the plots in the patent show less than
  0.02 mm. So at least one more number must be wrong. It could not be found. All three patents of
  the family print the same numbers. The picture is also about 5 % smaller than printed, so the
  expected values `y1`, `y2` and `y3` are doubtful.
- Signs: this patent prints four coefficients of surfaces 51, 54 and 57 without a minus sign, but
  the other two patents of the family have it. It is used here: x^0 y^4 of 51, x^0 y^2 and x^2 y^1
  of 54, x^2 y^1 of 57. The certificate of correction at the end of the PDF confirms x^2 y^1 of 54.
