# Camera lens with a mirror that changes its shape, a lens and a prism, focused at infinity, mirror plane

- lens: US6950245B2/example-5
- source: US6950245B2
- example: example 5, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for digital cameras and phones, by Olympus. A thin mirror folds the light by about 90
degrees. Voltages bend it, and this focuses the lens, so nothing has to move. This file has the lens
focused at infinity, mirror plane.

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
- Stop: surface 7.
- Entrance pupil diameter 1.66.
- Fields, field angle in deg as (x, y): (0, 0), (25.5, 0), (0, 19.65), (0, -19.65).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | asphere | 22 | 0.54 | 1.495 / 65 | surface 1 in the patent |
| 2 | sphere | 11.8 | 3.44 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | 0 | mirror | surface 3 in the patent, variable mirror |
| 5 | coordinate break |  | -0.24 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0 | air | surface 4 in the patent, stop |
| 8 | coordinate break |  | -0.03 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 5 in the patent |
| 11 | coordinate break |  | -0.28 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 14 | coordinate break |  | -2.16 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 17 | coordinate break |  | 4.45 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | air | surface 8 in the patent |
| 20 | coordinate break |  | 0.7 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.421E-05 | -9.9065E-06 | 1.1124E-06 | -3.103E-08 |

| term | surface 10 | surface 13 | surface 16 | surface 19 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 6.1295E-02 | 1.2426E-02 | 1.8321E-02 | -5.5356E-02 |
| x^0 y^2 | 3.9654E-02 | 1.519E-02 | 1.4688E-02 | 4.0768E-02 |
| x^2 y^1 | 1.0685E-03 | 6.4772E-04 | 4.6539E-04 | -5.9738E-03 |
| x^0 y^3 | 4.1023E-03 | 2.3776E-03 | 2.8609E-03 | 4.9578E-02 |
| x^4 y^0 | 6.2844E-04 | -2.2208E-04 | -6.2302E-05 | -4.3522E-05 |
| x^2 y^2 | 1.6803E-04 | -2.4289E-04 | 4.6144E-05 | 7.9267E-03 |
| x^0 y^4 | -5.3019E-05 | -3.748E-04 | 9.9163E-05 | -1.4149E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 42.88 | 0 | 0 | decenter first |
| 5 | 0 | 0 | -42.88 | 0 | 0 | tilts first |
| 6 | 0 | 3.3 | -87.76 | 0 | 0 | decenter first |
| 8 | 0 | -3.3 | 87.76 | 0 | 0 | tilts first |
| 9 | 0 | 3.61 | -90.66 | 0 | 0 | decenter first |
| 11 | 0 | -3.61 | 90.66 | 0 | 0 | tilts first |
| 12 | 0 | 9.08 | 109.68 | 0 | 0 | decenter first |
| 14 | 0 | -9.08 | -109.68 | 0 | 0 | tilts first |
| 15 | 0 | 6.71 | -20.6 | 0 | 0 | decenter first |
| 17 | 0 | -6.71 | 20.6 | 0 | 0 | tilts first |
| 18 | 0 | 6.21 | -2.21 | 0 | 0 | decenter first |
| 20 | 0 | -6.21 | 2.21 | 0 | 0 | tilts first |
| 21 | 0 | 6.08 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, geometric mean of x and y |  | 4.98 | mm | 0.0424 | printed | table (537) in text.md |
| x | half width of the picture, x of the chief ray | field (25.5, 0) deg | 2.24 | mm | 0.045 | printed | (462) in text.md |
| y | half height of the picture, half the distance of the two chief rays | fields (0, 19.65) and (0, -19.65) deg | 1.68 | mm | 0.035 | printed | (462) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 4 um rms in the middle and 13 um or less at the middle of the four sides of the
  picture, for the full pupil. This tests the whole table together with the shape of the mirror.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used has
  a file of its own: example-5, example-5-near. They are the same lens. The patent also prints the
  shape for 300 mm.
- The patent gives all places in the axes of the first surface. Each tilted surface stands between
  two coordinate breaks, and the second one undoes the first. A thickness is the step in Z to the
  next surface and is negative where the light turns back. Calculated focal length 5.126 mm in x and
  4.910 mm in y.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here. The
  coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5.
- In the row "Displacement and tilt(2)" the name of the angle alpha is misprinted as beta. US
  6,833,966 B2, with the same tables, prints alpha.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
