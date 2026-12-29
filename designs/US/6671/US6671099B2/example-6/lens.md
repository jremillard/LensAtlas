# Camera lens with free-form surfaces that folds the light, two prisms and a front lens, wide angle

- lens: US6671099B2/example-6
- source: US6671099B2
- example: example 6, in text.md
- type: camera lens
- elements: 3
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 32.05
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
- Entrance pupil diameter 1.06.
- Fields, field angle in deg as (x, y): (0, 0), (32.05, 0), (0, 25.35), (0, -25.35), (32.05, 25.35),
  (32.05, -25.35).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 24.1 | 0.5 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | sphere | 8.92 | 0.5 | air | surface 2 in the patent |
| 3 | XY polynomial | infinity | 2.95 | 1.5254 / 55.8 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | -0.2 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0.01 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0 | air | surface 6 in the patent, stop |
| 12 | coordinate break |  | 0 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 7 in the patent |
| 15 | coordinate break |  | -0.27 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 18 | coordinate break |  | -2.98 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | surface 9 in the patent |
| 21 | coordinate break |  | 5.77 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | air | surface 10 in the patent |
| 24 | coordinate break |  | 1.25 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 8 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.8714E-02 | -4.2753E-03 | 6.9069E-04 | -1.3766E-02 | 2.159E-02 | 2.0467E-02 | 1.2807E-01 |
| x^0 y^2 | 8.404E-02 | 1.9133E-02 | 8.4968E-03 | 1.7379E-02 | 1.3277E-02 | 2.3538E-02 | 1.8328E-03 |
| x^2 y^1 | -1.7945E-03 | -2.4842E-03 | -3.4825E-02 | -2.2103E-02 | 3.9835E-05 | -4.916E-04 | 8.2578E-04 |
| x^0 y^3 | -2.5019E-03 | 1.174E-03 | 3.0785E-03 | -8.8392E-03 | -2.2243E-04 | -6.5792E-04 | -8.0129E-03 |
| x^4 y^0 | 2.0601E-05 | 2.7754E-04 | 6.041E-04 | 8.8139E-04 | -8.5016E-05 | 1.2545E-04 | -1.4845E-03 |
| x^2 y^2 | -7.1856E-04 | -1.9087E-04 | 4.0374E-03 | 1.8399E-04 | 9.8488E-05 | -4.85E-05 | 2.2055E-03 |
| x^0 y^4 | 1.813E-04 | -9.47E-06 | 4.4752E-04 | -7.1512E-04 | -7.2585E-05 | 8.1542E-05 | 2.3496E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 43.39 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -43.39 | 0 | 0 | tilts first |
| 7 | 0 | 3.6 | -100.93 | 0 | 0 | decenter first |
| 9 | 0 | -3.6 | 100.93 | 0 | 0 | tilts first |
| 10 | 0 | 4.39 | -90 | 0 | 0 | decenter first |
| 12 | 0 | -4.39 | 90 | 0 | 0 | tilts first |
| 13 | 0 | 4.69 | -97.97 | 0 | 0 | decenter first |
| 15 | 0 | -4.69 | 97.97 | 0 | 0 | tilts first |
| 16 | 0 | 11.81 | 110.44 | 0 | 0 | decenter first |
| 18 | 0 | -11.81 | -110.44 | 0 | 0 | tilts first |
| 19 | 0 | 8.61 | -22.8 | 0 | 0 | decenter first |
| 21 | 0 | -8.61 | 22.8 | 0 | 0 | tilts first |
| 22 | 0 | 8.48 | 3.87 | 0 | 0 | decenter first |
| 24 | 0 | -8.48 | -3.87 | 0 | 0 | tilts first |
| 25 | 0 | 8.48 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, mean x of the two corner chief rays | fields (32.05, 25.35) and (32.05, -25.35) deg | 1.8 | mm | 0.036 | printed | picture size in text.md |
| y | half height of the picture, half the distance in y of the two corner chief rays | fields (32.05, 25.35) and (32.05, -25.35) deg | 1.35 | mm | 0.027 | printed | picture size in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 2 um rms in the middle and 12 um or less at the edges and corners, for the full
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
