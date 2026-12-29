# Camera lens with a mirror that changes its shape, 1.8x zoom, wide end, mirror curved

- lens: US6950245B2/example-7-wide
- source: US6950245B2
- example: example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens for digital cameras and phones, by Olympus. A thin mirror folds the light by about
90 degrees. Voltages bend it, and this keeps the picture sharp while zooming and focuses, so fewer
lens groups have to move. This file has the lens at the wide end, mirror curved.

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
- Entrance pupil diameter 1.814.
- Fields, field angle in deg as (x, y): (0, 0), (21.5, 0), (0, 16.5), (0, -16.5).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 35.1214 | 1 | 1.78472 / 25.68 | surface 1 in the patent |
| 2 | sphere | 167.8232 | 1 | air | surface 2 in the patent |
| 3 | sphere | -130.3582 | 0.2969 | 1.51633 / 64.14 | surface 3 in the patent |
| 4 | asphere | 11.4689 | 18.7302 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent, variable mirror |
| 7 | coordinate break |  | -4.3019 |  |  |
| 8 | sphere | -7.7555 | -2.3 | 1.58913 / 61.14 | surface 6 in the patent |
| 9 | sphere | 32.1532 | -2.2082 | air | surface 7 in the patent, stop |
| 10 | sphere | 5.7308 | -0.6694 | 1.84666 / 23.78 | surface 8 in the patent |
| 11 | sphere | -15.1681 | -3.3214 | air | surface 9 in the patent |
| 12 | sphere | -15.3016 | -2 | 1.6968 / 55.53 | surface 10 in the patent |
| 13 | sphere | 13.8966 | -0.3 | air | surface 11 in the patent |
| 14 | sphere | -8.9786 | -5.3922 | 1.58913 / 61.14 | surface 12 in the patent |
| 15 | asphere | 11.0623 | -0.6387 | air | surface 13 in the patent |
| 16 | sphere | 49.9212 | -1 | 1.51633 / 64.14 | surface 14 in the patent |
| 17 | sphere | -69.5147 | -1.1964 | air | surface 15 in the patent |
| 18 | sphere | infinity | -1.44 | 1.54771 / 62.84 | surface 16 in the patent |
| 19 | sphere | infinity | -0.1 | air | surface 17 in the patent |
| 20 | sphere | infinity | -0.6 | 1.51633 / 64.14 | surface 18 in the patent |
| 21 | sphere | infinity | -2.1 | air | surface 19 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.4142E-04 | 1.4501E-07 | 1.0445E-08 | -4.0703E-13 |
| 15 | 0 | -2.8728E-03 | 1.4022E-04 | -3.9838E-06 | 3.4424E-10 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^2 y^0 | -7.2848E-04 |
| x^0 y^2 | -8.1095E-04 |
| x^2 y^1 | 3.4637E-05 |
| x^0 y^3 | 2.3972E-06 |
| x^4 y^0 | -4.4633E-05 |
| x^2 y^2 | 4.9175E-05 |
| x^0 y^4 | -9.5845E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.03 | printed | image plane of the table of example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 17 um rms in the middle and 31 um or less at the middle of the four sides of the
  picture, for the full pupil. This tests the whole table together with the shape of the mirror.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used has
  a file of its own: example-7, example-7-wide, example-7-tele. They are the same lens.
- The printed focal length is the one of the lens without the power of the mirror (text.md says so).
  It is 5.0801 mm. With the curved mirror the calculated one is 5.158 mm in x and 5.256 mm in y, so
  it is no expected value here.
- The patent lets the light always run along +z and turns the axes by twice the mirror tilt plus 180
  degrees. Here the axes turn by twice the tilt only, as in most programs. So all thicknesses, radii
  and aspheric terms behind the mirror have the opposite sign of the print, and shifts in y too.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here. The
  coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5.
- The half field is calculated from the printed size of the picture sensor and the focal length.
- The entrance pupil diameter is the focal length 5.0801 divided by F/2.8.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
