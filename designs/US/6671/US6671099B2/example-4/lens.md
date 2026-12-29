# Camera lens with free-form surfaces that folds the light, two prisms, a lens and a doublet

- lens: US6671099B2/example-4
- source: US6671099B2
- example: example 4, in text.md
- type: camera lens
- elements: 5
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
- Stop: surface 11.
- Entrance pupil diameter 1.77.
- Fields, field angle in deg as (x, y): (0, 0), (25.65, 0), (0, 19.8), (0, -19.8), (25.65, 19.8),
  (25.65, -19.8).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 35, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 0.98 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | XY polynomial | infinity | 1.81 | air | surface 2 in the patent |
| 3 | XY polynomial | infinity | 3.51 | 1.5254 / 55.8 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | -0.64 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 9 | coordinate break |  | -0.1 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0 | air | surface 6 in the patent, stop |
| 12 | coordinate break |  | -0.04 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | 26.42 | 0 | 1.4875 / 70.2 | surface 7 in the patent |
| 15 | coordinate break |  | -0.08 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -25.56 | 0 | 1.8467 / 23.8 | surface 8 in the patent |
| 18 | coordinate break |  | -0.02 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | 91.83 | 0 | air | surface 9 in the patent |
| 21 | coordinate break |  | -0.05 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 10 in the patent |
| 24 | coordinate break |  | -0.61 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | mirror | surface 11 in the patent |
| 27 | coordinate break |  | -3.22 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | infinity | 0 | mirror | surface 12 in the patent |
| 30 | coordinate break |  | 7.11 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 0 | air | surface 13 in the patent |
| 33 | coordinate break |  | 1.28 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 5 | surface 8 | surface 23 | surface 26 | surface 29 | surface 32 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 2E-02 | 5E-02 | 1.259E-02 | 1.2623E-03 | -1.2986E-03 | -5.7722E-03 | 1.2923E-02 | 2.0834E-02 | 9.0843E-03 |
| x^0 y^2 | 2E-02 | 5E-02 | 2.2298E-02 | 7.4927E-03 | -2.157E-02 | 1.4384E-02 | 1.0533E-02 | 1.6339E-02 | 3.1887E-02 |
| x^2 y^1 |  |  | -1.4601E-03 | -3.549E-04 | -7.7391E-04 |  | 2.2071E-04 | -2.1295E-04 |  |
| x^0 y^3 |  |  | -2.2701E-03 | 6.6809E-05 | 1.8483E-03 |  | 2.7636E-04 | -5.535E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 39.68 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -39.68 | 0 | 0 | tilts first |
| 7 | 0 | 3.43 | -108.31 | 0 | 0 | decenter first |
| 9 | 0 | -3.43 | 108.31 | 0 | 0 | tilts first |
| 10 | 0 | 4.24 | -90 | 0 | 0 | decenter first |
| 12 | 0 | -4.24 | 90 | 0 | 0 | tilts first |
| 13 | 0 | 4.59 | -85.88 | 0 | 0 | decenter first |
| 15 | 0 | -4.59 | 85.88 | 0 | 0 | tilts first |
| 16 | 0 | 6.19 | -89 | 0 | 0 | decenter first |
| 18 | 0 | -6.19 | 89 | 0 | 0 | tilts first |
| 19 | 0 | 6.79 | -84.87 | 0 | 0 | decenter first |
| 21 | 0 | -6.79 | 84.87 | 0 | 0 | tilts first |
| 22 | 0 | 7.11 | -87.92 | 0 | 0 | decenter first |
| 24 | 0 | -7.11 | 87.92 | 0 | 0 | tilts first |
| 25 | 0 | 14.23 | 109.61 | 0 | 0 | decenter first |
| 27 | 0 | -14.23 | -109.61 | 0 | 0 | tilts first |
| 28 | 0 | 10.91 | -21.91 | 0 | 0 | decenter first |
| 30 | 0 | -10.91 | 21.91 | 0 | 0 | tilts first |
| 31 | 0 | 10.65 | 5.96 | 0 | 0 | decenter first |
| 33 | 0 | -10.65 | -5.96 | 0 | 0 | tilts first |
| 34 | 0 | 10.65 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, mean x of the two corner chief rays | fields (25.65, 19.8) and (25.65, -19.8) deg | 2.4 | mm | 0.1311 | printed | picture size in text.md |
| y | half height of the picture, half the distance in y of the two corner chief rays | fields (25.65, 19.8) and (25.65, -19.8) deg | 1.8 | mm | 0.1518 | printed | picture size in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 4 um rms in the middle and 7 um or less at the edges and corners, for the full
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
