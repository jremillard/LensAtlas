# Folded camera lens, one plastic prism with 4 free-form faces, f = 3.97 mm, F/2.8

- lens: US6124989A/example-2
- source: US6124989A
- example: example 2, in text.md
- type: camera lens
- elements: 1
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens that is one single piece of plastic, by Olympus. The light enters through one face of
the prism, is reflected twice inside and leaves through the fourth face. All four faces are
free-form surfaces that share the work of the lenses. It was meant for a digital camera or for the
finder of a camera.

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
- Stop: surface 6.
- Entrance pupil diameter 1.42.
- Fields, field angle in deg as (x, y): (0, 0), (31.7, 0), (0, 24.9), (0, -24.9).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.44 | air | reference plane |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 9.1892 | 0 | 1.4924 / 81.8 | surface 2 in the patent |
| 4 | coordinate break |  | 6.87 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | 34.1348 | 0 | mirror | surface 3 in the patent, stop |
| 7 | coordinate break |  | -4.23 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -13.112 | 0 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 5.98 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | -14.6648 | 0 | air | surface 5 in the patent |
| 13 | coordinate break |  | 3.48200223 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.0834E-01 | 4.1696E-03 | 5.0333E-03 | 1.3687E-01 |
| x^0 y^2 | -3.4489E-03 | 3.9862E-02 | 3.203E-03 | 8.1673E-02 |
| x^2 y^1 | 2.1849E-03 | -1.7889E-03 | 1.3975E-04 | -1.9479E-03 |
| x^0 y^3 | -4.0631E-03 | -2.5822E-03 | 7.2872E-05 | 3.4536E-03 |
| x^4 y^0 | -8.4242E-04 | -3.7668E-05 | 2.5251E-05 | -2.8276E-04 |
| x^2 y^2 | 1.6661E-04 | 1.1071E-03 | 3.1122E-05 | 1.9933E-03 |
| x^0 y^4 | -2.8148E-04 | -4.2278E-04 | -9.3962E-07 | -5.5511E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -18.16 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 18.16 | 0 | 0 | tilts first |
| 5 | 0 | 0.73 | 29.01 | 0 | 0 | decenter first |
| 7 | 0 | -0.73 | -29.01 | 0 | 0 | tilts first |
| 8 | 0 | 9.46 | -128.45 | 0 | 0 | decenter first |
| 10 | 0 | -9.46 | 128.45 | 0 | 0 | tilts first |
| 11 | 0 | 4.62 | 32.19 | 0 | 0 | decenter first |
| 13 | 0 | -4.62 | -32.19 | 0 | 0 | tilts first |
| 14 | 0 | 1.44828745 | 42.33 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, x of the chief ray | field (31.7, 0) deg | 2.4 | mm | 0.08 | printed | image height 4.8 x 3.6 mm in text.md |
| y | half height of the picture, half the distance between the y of the two chief rays | fields (0, 24.9) and (0, -24.9) deg | 1.8 | mm | 0.08 | printed | image height 4.8 x 3.6 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient of y^2 of the second free-form surface is printed with the name C_5, which would
  be xy. It is read as C_6: the surfaces are symmetric to the YZ plane, and all others have C_6.
- C_15 (y^4) of the second free-form surface is printed as -4.2278e-3. With -4.2278e-4 the spots get
  as small as in the other examples (0.013 mm rms on the axis in place of 0.04 mm). So -4.2278e-4 is
  used.
- The spots are 0.013 mm rms on the axis and 0.024 mm or less at the edges of the picture. This
  tests the whole table.
- The patent gives the focal length 3.97 mm. It is not an expected value, because such a prism has a
  slightly different one in x and y.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of surface 1. So each
  surface stands between two coordinate breaks, and the second one undoes the first. A thickness is
  the step in Z to the next surface and is negative where the light turns back.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here.
- The coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15 of the patent belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
