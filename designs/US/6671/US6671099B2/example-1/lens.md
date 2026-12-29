# Camera lens with free-form surfaces that folds the light, two prisms

- lens: US6671099B2/example-1
- source: US6671099B2
- example: example 1, in text.md
- type: camera lens
- elements: 3
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25.65
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat camera lens for small picture sensors, by Olympus. Two glass or plastic prisms fold the
light, and their free-form faces also focus it. The two light paths in the rear part cross each
other, which keeps it small. There is no picture in between.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y, a positive tilt about y turns it towards +x. Its thickness
  follows the new z axis.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter 1.77.
- Fields, field angle in deg as (x, y): (0, 0), (25.65, 0), (0, 19.8), (0, -19.8), (25.65, 19.8),
  (25.65, -19.8).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 3.28 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | -0.09 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | air | surface 3 in the patent |
| 7 | coordinate break |  | 0.04 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 0 | air | surface 4 in the patent, stop |
| 10 | coordinate break |  | 0.02 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 5 in the patent |
| 13 | coordinate break |  | 0.06 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 16 | coordinate break |  | -3.06 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 19 | coordinate break |  | 5.39 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | air | surface 8 in the patent |
| 22 | coordinate break |  | 0.97 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity | 0 | 1.523 / 55 | surface 9 in the patent, filter |
| 25 | coordinate break |  | 0.55 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 0 | air | surface 10 in the patent |
| 28 | coordinate break |  | 0.7 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 6 | surface 12 | surface 15 | surface 18 | surface 21 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.0876E-02 | -3.4639E-03 | 8.2999E-03 | -1.1382E-02 | 1.5705E-02 | 1.6748E-02 | 3.0031E-02 |
| x^0 y^2 | 1.8722E-02 | 8.1383E-03 | -1.3417E-02 | 8.5352E-03 | 1.0829E-02 | 1.7942E-02 | 4.145E-02 |
| x^2 y^1 | 3.8132E-03 | -1.9758E-04 | -1.1302E-02 | -3.7586E-04 | 1.2441E-03 | 3.975E-04 | -9.0781E-03 |
| x^0 y^3 | -2.3015E-03 | 2.9221E-04 | 3.679E-03 | -2.4037E-03 | -1.279E-04 | -2.5862E-04 | 5.6794E-03 |
| x^4 y^0 | -9.4351E-04 | -5.5124E-05 | -6.3232E-03 | -6.7309E-03 | 2.8097E-05 | 5.0733E-05 | -1.8767E-03 |
| x^2 y^2 | 7.189E-04 | 1.5479E-04 | 1.0246E-03 | 1.8517E-04 | 1.7091E-04 | -1.4261E-04 | -2.8469E-03 |
| x^0 y^4 | -2.0238E-04 | 6.6936E-05 | -2.8677E-03 | -2.409E-03 | -5.2403E-05 | 4.9657E-05 | 2.0722E-04 |
| x^4 y^1 | 7.5766E-07 | -8.5001E-05 | -2.5809E-05 | 3.3122E-06 | 7.588E-06 | 1.0228E-06 | 5.7808E-06 |
| x^2 y^3 | 6.5506E-06 | 2.5214E-05 | 7.565E-05 | -3.6259E-05 | -6.5573E-06 | 1.2043E-06 | -3.5047E-06 |
| x^0 y^5 | -2.2659E-06 | 5.5366E-06 | 2.5953E-05 | 6.6768E-06 | -8.0334E-06 | -4.9047E-06 | -3.9132E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 44.2 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -44.2 | 0 | 0 | tilts first |
| 5 | 0 | 3.28 | -103.12 | 0 | 0 | decenter first |
| 7 | 0 | -3.28 | 103.12 | 0 | 0 | tilts first |
| 8 | 0 | 3.8 | -90 | 0 | 0 | decenter first |
| 10 | 0 | -3.8 | 90 | 0 | 0 | tilts first |
| 11 | 0 | 4.1 | -97.44 | 0 | 0 | decenter first |
| 13 | 0 | -4.1 | 97.44 | 0 | 0 | tilts first |
| 14 | 0 | 11.38 | 112.23 | 0 | 0 | decenter first |
| 16 | 0 | -11.38 | -112.23 | 0 | 0 | tilts first |
| 17 | 0 | 8.21 | -20.54 | 0 | 0 | decenter first |
| 19 | 0 | -8.21 | 20.54 | 0 | 0 | tilts first |
| 20 | 0 | 7.75 | 14.05 | 0 | 0 | decenter first |
| 22 | 0 | -7.75 | -14.05 | 0 | 0 | tilts first |
| 23 | 0 | 7.75 | 0 | 0 | 0 | decenter first |
| 25 | 0 | -7.75 | 0 | 0 | 0 | tilts first |
| 26 | 0 | 7.75 | 0 | 0 | 0 | decenter first |
| 28 | 0 | -7.75 | 0 | 0 | 0 | tilts first |
| 29 | 0 | 7.75 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, mean x of the two corner chief rays | fields (25.65, 19.8) and (25.65, -19.8) deg | 2.4 | mm | 0.048 | printed | picture size in text.md |
| y | half height of the picture, half the distance in y of the two corner chief rays | fields (25.65, 19.8) and (25.65, -19.8) deg | 1.8 | mm | 0.0483 | printed | picture size in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 4 um rms in the middle and 8 um or less at the edges and corners, for the full
  pupil. This tests the whole table.
- The field angles are half of the printed horizontal and vertical field angles. The expected
  picture size is the size of the picture sensor. The chief rays go through the center of the stop.
- The patent gives all places (X, Y, Z) and tilts in the axes of surface 1. Each tilted surface
  stands between two coordinate breaks, and the second one undoes the first. A thickness is the step
  in Z to the next surface and is negative where the light turns back.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here.
- The coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 of the patent belong to
  x^2, y^2, x^2 y, y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5. The ray trace confirms this.
- The patent also gives F/2.8 for this entrance pupil.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
