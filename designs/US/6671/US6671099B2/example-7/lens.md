# Camera lens with free-form surfaces that folds the light, a front lens and three mirrors

- lens: US6671099B2/example-7
- source: US6671099B2
- example: example 7, in text.md
- type: camera lens
- elements: 1
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25.15
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat camera lens for small picture sensors, by Olympus. Three free-form mirrors fold the
light and focus it behind one weak lens. The two light paths in the rear part cross each other,
which keeps it small. There is no picture in between.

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
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 1.53 | 1.5163 / 64.1 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | air | surface 2 in the patent |
| 4 | coordinate break |  | 2.87 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent |
| 7 | coordinate break |  | -0.86 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 0 | air | surface 4 in the patent, stop |
| 10 | coordinate break |  | -1.19 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 13 | coordinate break |  | -2.61 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 16 | coordinate break |  | 6.48 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 6 | surface 12 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -2.7232E-02 | 9.4468E-03 | 1.9919E-03 | 2.1674E-02 | 2.4519E-02 |
| x^0 y^2 | -9.01E-03 | -2.8157E-03 | 1.2928E-02 | 2.0348E-02 | 2.0736E-02 |
| x^2 y^1 |  |  | 1.5372E-03 | 1.1708E-03 | 1.1245E-03 |
| x^0 y^3 |  |  | 1.0348E-03 | 1.0584E-03 | 5.6883E-04 |
| x^4 y^0 | -7.5054E-04 | -8.9741E-04 | 1.0484E-04 | -9.7033E-05 | 1.9501E-04 |
| x^2 y^2 | 2.1618E-03 | 1.9448E-03 | 1.4866E-04 | 1.7073E-05 | -6.5199E-05 |
| x^0 y^4 | 1.4549E-05 | -3.378E-04 | 1.9176E-04 | -8.8757E-05 | 6.9428E-05 |
| x^4 y^1 |  |  | -1.7543E-04 | -8.4597E-05 | -1.0562E-04 |
| x^2 y^3 |  |  | -3.2877E-05 | -1.0497E-04 | -1.1938E-04 |
| x^0 y^5 |  |  | 2.0962E-05 | 1.0517E-05 | 8.1141E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0.9 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -0.9 | 0 | 0 | tilts first |
| 5 | 0 | 0.02 | 39.83 | 0 | 0 | decenter first |
| 7 | 0 | -0.02 | -39.83 | 0 | 0 | tilts first |
| 8 | 0 | 4.95 | -90 | 0 | 0 | decenter first |
| 10 | 0 | -4.95 | 90 | 0 | 0 | tilts first |
| 11 | 0 | 11.79 | 104.17 | 0 | 0 | decenter first |
| 13 | 0 | -11.79 | -104.17 | 0 | 0 | tilts first |
| 14 | 0 | 8.47 | -25.9 | 0 | 0 | decenter first |
| 16 | 0 | -8.47 | 25.9 | 0 | 0 | tilts first |
| 17 | 0 | 8.47 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, mean x of the two corner chief rays | fields (25.15, 19.55) and (25.15, -19.55) deg | 1.8 | mm | 0.08855 | printed | picture size in text.md |
| y | half height of the picture, half the distance in y of the two corner chief rays | fields (25.15, 19.55) and (25.15, -19.55) deg | 1.35 | mm | 0.10235 | printed | picture size in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One term of surface 2 is printed as C_10 1.9448e-3. It stands where C_13 (x^2 y^2) belongs, and US
  6,900,950 B2, which repeats the tables, prints C_13. So C_13 is used. The picture is then sharp
  within 0.02 mm rms, against 0.13 mm.
- The spots are 6 um rms in the middle and 18 um or less at the edges and corners, for the full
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
