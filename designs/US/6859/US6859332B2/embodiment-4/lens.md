# Zoom lens with a deformable mirror that corrects the focus, 4.43 to 13.05 mm, embodiment 4

- lens: US6859332B2/embodiment-4
- source: US6859332B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. Behind the first lens a thin mirror folds the light by
90 degrees. Electrodes bend the mirror, and this keeps the picture sharp while other lenses move
for the zoom, and also when the object comes as near as 300 mm. A bent mirror that is hit at a
slant makes errors of its own, so the lenses are shifted a little to the side to cancel them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After the mirror the light runs the other way, so distances and radii change their sign. The
  material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K = 0 is a sphere.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i
  y^j. In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²),
  C15 (y⁴), C17 (x⁴y), C19 (x²y³), C21 (y⁵).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y.
  Its thickness follows the new z axis.
- The mirror changes its shape, C4 and so on, and its place at every position. The columns y8 and
  d8 are its shifts along its own y and z (Y and Z in the patent). "-y8" is the same number with
  the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Aperture: see the table.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 36, plane.

| position | object distance | d8 | y8 | d9 | d15 | d24 | d26 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | C17 | C19 | C21 | F-number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 0.0058 | -0.03 | -0.0058 | -14.919 | -1.702 | -2 | -4.701000E-04 | -2.355000E-04 | 4.917000E-06 | 1.956000E-06 | -4.932000E-07 | 1.960000E-07 | -6.048000E-08 | 4.701000E-07 | 1.035000E-07 | -5.516000E-08 | 2.4 |
| 2 | infinity | 0.0028 | 0.338 | -0.0028 | -8.321 | -1.5 | -8.804 | -2.019000E-04 | -1.028000E-04 | -6.248000E-06 | -4.002000E-06 | -2.006000E-06 | -1.223000E-06 | -5.001000E-07 | -1.488000E-07 | 1.271000E-07 | 2.286000E-08 | not given |
| 3 | infinity | 0.001 | 0.348 | -0.001 | -1.8 | -8.485 | -8.342 | -1.054000E-04 | -5.361000E-05 | -3.485000E-06 | -1.610000E-06 | 1.769000E-06 | 1.890000E-06 | 3.751000E-07 | 2.223000E-07 | 2.083000E-07 | 2.540000E-08 | 4.9 |
| 4 | 300 | 0.0097 | 0.192 | -0.0097 | -14.919 | -1.702 | -2 | -7.820000E-04 | -3.948000E-04 | -3.790000E-06 | -3.923000E-06 | -1.041000E-06 | 3.321000E-07 | -5.046000E-07 | -8.961000E-07 | 4.279000E-07 | -9.944000E-08 | 2.4 |
| 5 | 300 | 0.0068 | 0.508 | -0.0068 | -8.321 | -1.5 | -8.804 | -5.219000E-04 | -2.754000E-04 | -2.178000E-05 | -1.362000E-05 | -3.461000E-06 | -1.301000E-06 | -9.983000E-07 | -4.215000E-07 | 6.560000E-07 | 2.876000E-08 | not given |
| 6 | 300 | 0.0051 | 0.588 | -0.0051 | -1.8 | -8.485 | -8.342 | -4.337000E-04 | -2.319000E-04 | -2.184000E-05 | -1.155000E-05 | 1.253000E-06 | 1.199000E-06 | 1.483000E-08 | 2.954000E-07 | 3.502000E-07 | 4.060000E-08 | 4.9 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -47.743 | 1.5 | 1.8211 / 24.1 | surface 2 in the patent |
| 4 | even asphere | 6.887 | -1.5 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 7.6 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | coordinate break |  | d8 |  |  |
| 9 | XY polynomial | infinity | d9 | mirror | deformable mirror, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | coordinate break |  | -5.78 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -25.335 | -2.5 | 1.8467 / 23.8 | surface 9 in the patent |
| 14 | sphere | 14.68 | -1.1 | 1.801 / 35 | surface 10 in the patent |
| 15 | sphere | -35.517 | d15 | air | surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | -0.3 | air | stop, surface 12 in the patent |
| 18 | even asphere | -10.88 | -2.54 | 1.7433 / 49.3 | surface 13 in the patent |
| 19 | even asphere | -19.403 | -0.15 | air | surface 14 in the patent |
| 20 | sphere | -7.504 | -4 | 1.497 / 81.6 | surface 15 in the patent |
| 21 | sphere | 20.23 | -1.27 | air | surface 16 in the patent |
| 22 | sphere | -21.832 | -2.58 | 1.497 / 81.6 | surface 17 in the patent |
| 23 | sphere | 5.453 | -1.01 | 1.8211 / 24.1 | surface 18 in the patent |
| 24 | even asphere | -10.476 | d24 | air | surface 19 in the patent |
| 25 | sphere | -14.345 | -1 | 1.7725 / 49.6 | surface 20 in the patent |
| 26 | sphere | -7.807 | d26 | air | surface 21 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | -13.725 | -2.79 | 1.5831 / 59.4 | surface 22 in the patent |
| 29 | even asphere | 8.768 | -1 | air | surface 23 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | -1 | 1.5477 / 62.8 | surface 24 in the patent |
| 32 | sphere | infinity | -0.5 | air | surface 25 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 26 in the patent |
| 35 | sphere | infinity | -0.5 | air | surface 27 in the patent |
| 36 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.401300E-04 | -2.165900E-06 | -1.931300E-07 | 2.913200E-09 |
| 18 | 0 | 9.760500E-06 | 1.122700E-06 | 8.869000E-08 | 3.847400E-10 |
| 19 | 0 | -1.310700E-04 | 1.051900E-07 | 1.654200E-07 | -1.663300E-09 |
| 24 | 0 | -9.399000E-04 | -1.852400E-05 | -3.168300E-06 | 2.895500E-07 |
| 29 | 0 | -0.0011357 | 5.033300E-05 | -2.524900E-06 | 6.233000E-08 |

| term | surface 9 |
|---|---|
| K | 0 |
| x^2 y^0 | C4 |
| x^0 y^2 | C6 |
| x^2 y^1 | C8 |
| x^0 y^3 | C10 |
| x^4 y^0 | C11 |
| x^2 y^2 | C13 |
| x^0 y^4 | C15 |
| x^4 y^1 | C17 |
| x^2 y^3 | C19 |
| x^0 y^5 | C21 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.014 | 0 | 0 | 0 | decenter first |
| 5 | 0 | -0.014 | 0 | 0 | 0 | tilts first |
| 7 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 8 | 0 | y8 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -y8 | 0 | 0 | 0 | tilts first |
| 11 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 12 | 0 | 0.01 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.029 | 0 | 0 | 0 | decenter first |
| 27 | 0 | -0.145 | 0 | 0 | 0 | decenter first |
| 30 | 0 | 0.164 | 0 | 0 | 0 | decenter first |
| 33 | 0 | -0.091 | 0.907 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.43 | mm | 0.06 | printed | embodiment 4 in text.md |
| f_3 | focal length (absolute value) | position 3 | 13.05 | mm | 0.08 | printed | embodiment 4 in text.md |
| f_G2 | focal length of the group from surface 18 to 24 (absolute value) | alone in air | 11.96 | mm | 0.05 | printed | table of the conditions in text.md |

## Printed but not compared

- The shapes of the mirror at the limits of its travel (far point margin and near point margin),
  given for the autofocus.
- The values of the conditions.
- The curves of the aberrations in the drawings.

## Notes

- Positions 1 to 3: wide end, middle and long end with the object far away. Positions 4 to 6: the
  same with the object 300 mm away. The patent does not say from where this distance counts;
  surface 1 is taken.
- Aperture: the patent prints the F-number of the two ends only.
- Field: the patent does not give the size of the picture for this lens.
- Signs: the patent does not say clearly which way the angles and shifts count after the mirror.
  All combinations were tried with rays in embodiment 1. This one is the sharpest, and it is as
  sharp in the other embodiments.
- A6 of ASP[4]: the text prints 1.8524 x 10^-4. With 10^-5 the picture is sharp at all positions
  (0.002 instead of 0.03 to 0.18 mm); embodiment 5 has 1.5437 x 10^-5 there. A10 of ASP[3]: the
  text prints 1.6633 x 10^-8. With 10^-9 it is sharp, with 10^-8 blurred (0.15 to 0.45 mm);
  embodiment 5 has 1.5219 x 10^-9.
- Many powers of ten of ASP[3] to ASP[5] have lost their minus sign in the text ("10^7" for
  10^-7). They are read as negative.
- The table gives surface 18 the shift "decentration(1)". It is read as (5), like all surfaces
  around it.
- Check: rays were traced through this lens at every position with the full aperture. In the
  middle of the picture they meet within 0.0014, 0.0016, 0.0024, 0.0015, 0.0012, 0.0018 mm, root
  mean square, and at points about 1.4 mm to the side and 1 mm up and down within 0.0016, 0.0016,
  0.0026, 0.0028, 0.0027, 0.0032 mm. The middle position was taken with an F-number between the
  two ends.
