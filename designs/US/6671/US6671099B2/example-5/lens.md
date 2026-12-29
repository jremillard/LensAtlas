# Camera lens with free-form surfaces that folds the light, two prisms

- lens: US6671099B2/example-5
- source: US6671099B2
- example: example 5, in text.md
- type: camera lens
- elements: 2
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25.15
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
- Entrance pupil diameter 1.41.
- Fields, field angle in deg as (x, y): (0, 0), (25.15, 0), (0, 19.55), (0, -19.55), (25.15, 19.55),
  (25.15, -19.55).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 2.95 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | -0.4 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | air | surface 3 in the patent |
| 7 | coordinate break |  | -0.01 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 0 | air | surface 4 in the patent, stop |
| 10 | coordinate break |  | -0.02 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 5 in the patent |
| 13 | coordinate break |  | -0.54 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 16 | coordinate break |  | -2.04 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 19 | coordinate break |  | 4.18 |  |  |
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
| x^2 y^0 | 6.3181E-02 | -3.3697E-03 | 1.721E-01 | -1.2528E-01 | 3.1742E-02 | 2.8074E-02 | 6.9062E-02 |
| x^0 y^2 | 5.557E-02 | 2.5129E-02 | -5.8597E-02 | 7.4983E-04 | 1.3764E-02 | 2.293E-02 | 6.1563E-02 |
| x^2 y^1 | -3.3844E-03 | -2.9824E-03 | -3.1486E-02 | 1.8953E-02 | 4.0065E-03 | 8.0791E-04 | -2.7267E-02 |
| x^0 y^3 | -5.7782E-03 | 8.9613E-04 | 8.7575E-03 | -4.1145E-03 | 7.9962E-05 | -7.3036E-05 | 5.4367E-03 |
| x^4 y^0 | 1.7725E-04 | -4.8268E-05 | 7.245E-03 |  | -1.1218E-05 | 9.2368E-05 |  |
| x^2 y^2 | 1.8532E-03 | -4.596E-04 | 1.2987E-02 |  | 4.4854E-04 | -1.5571E-04 |  |
| x^0 y^4 | -6.6338E-04 | -1.0989E-04 | 3.3349E-04 |  | -5.4494E-05 | 4.2179E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 41.53 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -41.53 | 0 | 0 | tilts first |
| 5 | 0 | 3.25 | -106.12 | 0 | 0 | decenter first |
| 7 | 0 | -3.25 | 106.12 | 0 | 0 | tilts first |
| 8 | 0 | 3.77 | -89.24 | 0 | 0 | decenter first |
| 10 | 0 | -3.77 | 89.24 | 0 | 0 | tilts first |
| 11 | 0 | 4.07 | -103.24 | 0 | 0 | decenter first |
| 13 | 0 | -4.07 | 103.24 | 0 | 0 | tilts first |
| 14 | 0 | 9.29 | 106.73 | 0 | 0 | decenter first |
| 16 | 0 | -9.29 | -106.73 | 0 | 0 | tilts first |
| 17 | 0 | 6.8 | -23.77 | 0 | 0 | decenter first |
| 19 | 0 | -6.8 | 23.77 | 0 | 0 | tilts first |
| 20 | 0 | 6.57 | 8.88 | 0 | 0 | decenter first |
| 22 | 0 | -6.57 | -8.88 | 0 | 0 | tilts first |
| 23 | 0 | 6.57 | 0 | 0 | 0 | decenter first |
| 25 | 0 | -6.57 | 0 | 0 | 0 | tilts first |
| 26 | 0 | 6.57 | 0 | 0 | 0 | decenter first |
| 28 | 0 | -6.57 | 0 | 0 | 0 | tilts first |
| 29 | 0 | 6.57 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, mean x of the two corner chief rays | fields (25.15, 19.55) and (25.15, -19.55) deg | 1.8 | mm | 0.040825 | printed | picture size in text.md |
| y | half height of the picture, half the distance in y of the two corner chief rays | fields (25.15, 19.55) and (25.15, -19.55) deg | 1.35 | mm | 0.027 | printed | picture size in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 2 um rms in the middle and 4 um or less at the edges and corners, for the full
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
