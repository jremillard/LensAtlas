# Camera lens with free-form surfaces that folds the light, two prisms and two lenses

- lens: US6671099B2/example-3
- source: US6671099B2
- example: example 3, in text.md
- type: camera lens
- elements: 4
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
- Stop: surface 17.
- Entrance pupil diameter 1.77.
- Fields, field angle in deg as (x, y): (0, 0), (25.65, 0), (0, 19.8), (0, -19.8), (25.65, 19.8),
  (25.65, -19.8).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 0.98 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | XY polynomial | infinity | 1 | air | surface 2 in the patent |
| 3 | XY polynomial | infinity | 3.61 | 1.5254 / 55.8 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | -0.12 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 9 | coordinate break |  | -0.01 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 6 in the patent |
| 12 | coordinate break |  | -0.03 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | air | surface 7 in the patent |
| 15 | coordinate break |  | 0.13 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 8 in the patent, stop |
| 18 | coordinate break |  | 0.07 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 9 in the patent |
| 21 | coordinate break |  | -0.15 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | surface 10 in the patent |
| 24 | coordinate break |  | -2.9 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | mirror | surface 11 in the patent |
| 27 | coordinate break |  | 5.19 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | infinity | 0 | air | surface 12 in the patent |
| 30 | coordinate break |  | 1.49 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 5 | surface 8 | surface 11 | surface 14 | surface 20 | surface 23 | surface 26 | surface 29 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 2E-02 | 1E-01 | 1.7171E-02 | -3.9048E-03 | 5.6286E-03 | 3.8725E-02 | -4.2787E-02 | -7.0676E-02 | 1.7988E-02 | 1.8873E-02 | 9.2757E-02 |
| x^0 y^2 | 2E-02 | 1E-01 | 7.6775E-02 | 1.086E-02 | -6.0994E-03 | 5.1304E-02 | -3.9264E-02 | -3.3592E-02 | 1.1739E-02 | 1.6314E-02 | 2.3495E-02 |
| x^2 y^1 | 1.1946E-02 | 6.8147E-03 | 3.1854E-03 | -1.328E-04 | -1.8177E-02 | 3.2587E-03 | 3.3327E-03 | -2.3E-02 | -5.7338E-04 | 1.5726E-05 | -1.3938E-03 |
| x^0 y^3 | -5.8807E-04 | 4.9188E-03 | 3.3543E-03 | 5.5067E-04 | 6.0163E-03 | -1.1068E-03 | 2.4253E-03 | 6.7004E-03 | 2.9607E-04 | -2.8459E-04 | 2.7004E-04 |
| x^4 y^0 | -7.9166E-04 | 4.4453E-04 |  | -1.0727E-04 |  |  |  |  | -1.5221E-05 | -5.1367E-06 |  |
| x^2 y^2 | -7.1566E-04 | 1.4154E-03 |  | -1.5579E-04 |  |  |  |  | -2.0307E-04 | 1.1099E-04 |  |
| x^0 y^4 | -1.0835E-04 | 3.351E-04 |  | 1.2262E-06 |  |  |  |  | -1.2239E-04 | 1.2208E-04 |  |
| x^4 y^1 |  |  |  | -2.4134E-06 |  |  |  |  | 3.6665E-05 | 4.4417E-05 |  |
| x^2 y^3 |  |  |  | 1.8572E-06 |  |  |  |  | 2.0626E-05 | 2.5091E-05 |  |
| x^0 y^5 |  |  |  | 1.4336E-07 |  |  |  |  | 7.948E-07 | 5.1441E-08 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 44.06 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -44.06 | 0 | 0 | tilts first |
| 7 | 0 | 3.49 | -93.16 | 0 | 0 | decenter first |
| 9 | 0 | -3.49 | 93.16 | 0 | 0 | tilts first |
| 10 | 0 | 3.79 | -91.13 | 0 | 0 | decenter first |
| 12 | 0 | -3.79 | 91.13 | 0 | 0 | tilts first |
| 13 | 0 | 5.48 | -100.57 | 0 | 0 | decenter first |
| 15 | 0 | -5.48 | 100.57 | 0 | 0 | tilts first |
| 16 | 0 | 7.48 | -90 | 0 | 0 | decenter first |
| 18 | 0 | -7.48 | 90 | 0 | 0 | tilts first |
| 19 | 0 | 8.44 | -101.09 | 0 | 0 | decenter first |
| 21 | 0 | -8.44 | 101.09 | 0 | 0 | tilts first |
| 22 | 0 | 14.72 | 111.38 | 0 | 0 | decenter first |
| 24 | 0 | -14.72 | -111.38 | 0 | 0 | tilts first |
| 25 | 0 | 11.74 | -20.62 | 0 | 0 | decenter first |
| 27 | 0 | -11.74 | 20.62 | 0 | 0 | tilts first |
| 28 | 0 | 11.32 | 13.27 | 0 | 0 | decenter first |
| 30 | 0 | -11.32 | -13.27 | 0 | 0 | tilts first |
| 31 | 0 | 11.32 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, mean x of the two corner chief rays | fields (25.65, 19.8) and (25.65, -19.8) deg | 2.4 | mm | 0.055775 | printed | picture size in text.md |
| y | half height of the picture, half the distance in y of the two corner chief rays | fields (25.65, 19.8) and (25.65, -19.8) deg | 1.8 | mm | 0.113275 | printed | picture size in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C_17 (x^4 y) of surface 4 is printed as +2.4134e-6. US 6,900,950 B2, which repeats the tables,
  prints -2.4134e-6. With the minus sign the corners are sharper (0.003 and 0.005 mm rms against
  0.006 and 0.007 mm), so the minus sign is used. The difference is small.
- The spots are 1 um rms in the middle and 6 um or less at the edges and corners, for the full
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
