# Camera lens with a mirror that changes its shape, two prisms, focused at infinity, mirror plane

- lens: US6950245B2/example-4
- source: US6950245B2
- example: example 4, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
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
- Stop: surface 13.
- Entrance pupil diameter 1.66.
- Fields, field angle in deg as (x, y): (0, 0), (25.5, 0), (0, 19.65), (0, -19.65).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.495 / 65 | surface 1 in the patent |
| 2 | sphere | infinity | 2 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 0 | 1.5753 / 33.5 | surface 3 in the patent |
| 5 | coordinate break |  | 3.03 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | -0.26 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 11 | coordinate break |  | -0.21 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0 | air | surface 6 in the patent, stop |
| 14 | coordinate break |  | -0.07 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 7 in the patent |
| 17 | coordinate break |  | -0.45 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | air | surface 8 in the patent |
| 20 | coordinate break |  | -0.19 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 0 | mirror | surface 9 in the patent, variable mirror |
| 23 | coordinate break |  | 0.19 |  |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 0 | 1.5254 / 55.8 | surface 10 in the patent |
| 26 | coordinate break |  | -2.79 |  |  |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 0 | mirror | surface 11 in the patent |
| 29 | coordinate break |  | 5.03 |  |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | infinity | 0 | air | surface 12 in the patent |
| 32 | coordinate break |  | 1.15 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 7 | surface 10 | surface 16 | surface 19 | surface 25 | surface 28 | surface 31 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -5.5517E-02 | 7.5064E-04 | -2.9178E-02 | 4.1055E-02 | 4.481E-02 | 4.481E-02 | 4.7561E-03 | 7.6293E-02 |
| x^0 y^2 | 2.0486E-03 | 4.7195E-03 | -2.5537E-02 | -1.6467E-03 | 1.9137E-02 | 1.9137E-02 | 2.4333E-02 | 8.4242E-02 |
| x^2 y^1 | 8.281E-03 | 1.0011E-03 | -1.2147E-04 | 1.3429E-02 | 4.6577E-03 | 4.6577E-03 | 1.4691E-04 | -1.6163E-03 |
| x^0 y^3 | -8.5302E-04 | 2.0023E-04 | -3.0816E-03 | -5.191E-03 | 6.0341E-04 | 6.0341E-04 | -2.3047E-04 | 2.1965E-02 |
| x^4 y^0 | -6.701E-04 | 5.3288E-04 | -3.5993E-03 | -3.2802E-03 | -2.4116E-04 | -2.4116E-04 | 3.0443E-04 | -1.0794E-02 |
| x^2 y^2 | -1.3461E-05 | 2.4016E-04 | -7.7931E-04 | -4.5662E-04 | -8.9014E-04 | -8.9014E-04 | 4.4181E-04 | 1.0773E-02 |
| x^0 y^4 | -3.2629E-05 | -3.3745E-06 | 1.8634E-03 | 2.5734E-03 | -1.8792E-04 | -1.8792E-04 | 6.319E-05 | 1.5515E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18.9 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 18.9 | 0 | 0 | tilts first |
| 6 | 0 | 0.37 | 39.12 | 0 | 0 | decenter first |
| 8 | 0 | -0.37 | -39.12 | 0 | 0 | tilts first |
| 9 | 0 | 3.54 | -81.85 | 0 | 0 | decenter first |
| 11 | 0 | -3.54 | 81.85 | 0 | 0 | tilts first |
| 12 | 0 | 4.47 | -80.38 | 0 | 0 | decenter first |
| 14 | 0 | -4.47 | 80.38 | 0 | 0 | tilts first |
| 15 | 0 | 4.8 | -79.47 | 0 | 0 | decenter first |
| 17 | 0 | -4.8 | 79.47 | 0 | 0 | tilts first |
| 18 | 0 | 10.81 | 112.18 | 0 | 0 | decenter first |
| 20 | 0 | -10.81 | -112.18 | 0 | 0 | tilts first |
| 21 | 0 | 11.32 | 106.68 | 0 | 0 | decenter first |
| 23 | 0 | -11.32 | -106.68 | 0 | 0 | tilts first |
| 24 | 0 | 10.81 | 112.18 | 0 | 0 | decenter first |
| 26 | 0 | -10.81 | -112.18 | 0 | 0 | tilts first |
| 27 | 0 | 8.57 | -19.23 | 0 | 0 | decenter first |
| 29 | 0 | -8.57 | 19.23 | 0 | 0 | tilts first |
| 30 | 0 | 7.71 | 11.18 | 0 | 0 | decenter first |
| 32 | 0 | -7.71 | -11.18 | 0 | 0 | tilts first |
| 33 | 0 | 7.53 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, geometric mean of x and y |  | 5.79 | mm | 0.0232 | printed | table (537) in text.md |
| x | half width of the picture, x of the chief ray | field (25.5, 0) deg | 2.24 | mm | 0.045 | printed | (462) in text.md |
| y | half height of the picture, half the distance of the two chief rays | fields (0, 19.65) and (0, -19.65) deg | 1.68 | mm | 0.0564 | printed | (462) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 8 um rms in the middle and 22 um or less at the middle of the four sides of the
  picture, for the full pupil. This tests the whole table together with the shape of the mirror.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used has
  a file of its own: example-4, example-4-near. They are the same lens. The patent also prints the
  shape for 300 mm.
- The patent gives all places in the axes of the first surface. Each tilted surface stands between
  two coordinate breaks, and the second one undoes the first. A thickness is the step in Z to the
  next surface and is negative where the light turns back. Calculated focal length 6.354 mm in x and
  5.293 mm in y.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here. The
  coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
