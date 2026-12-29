# Camera lens with a mirror that changes its shape, 2x zoom, long end, mirror curved

- lens: US6950245B2/example-8-tele
- source: US6950245B2
- example: example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 16.0
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens for digital cameras and phones, by Olympus. A thin mirror folds the light by about
90 degrees. Voltages bend it, and this keeps the picture sharp while zooming and focuses, so fewer
lens groups have to move. This file has the lens at the long end, mirror curved.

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
- Stop: surface 14.
- Entrance pupil diameter 2.201.
- Fields, field angle in deg as (x, y): (0, 0), (16, 0), (0, 12.1), (0, -12.1).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | -16.83 | 1.01 | 1.7748 / 50.1 | surface 1 in the patent |
| 3 | asphere | 8.84 | 6.51 | air | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | coordinate break |  | 0.003 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent, variable mirror |
| 8 | coordinate break |  | -0.003 |  |  |
| 9 | coordinate break |  | -4 |  |  |
| 10 | sphere | -7.66 | -1.37 | 1.7359 / 31 | surface 4 in the patent |
| 11 | sphere | -6.63 | -0.16 | air | surface 5 in the patent |
| 12 | sphere | -11.46 | -1.2 | 1.785 / 45.2 | surface 6 in the patent |
| 13 | sphere | -26.59 | -0.1 | air | surface 7 in the patent |
| 14 | sphere | infinity | -0.1 | air | surface 8 in the patent, stop |
| 15 | coordinate break |  | 0 |  |  |
| 16 | asphere | -6.92 | -2.5 | 1.5764 / 60.3 | surface 9 in the patent |
| 17 | sphere | -43.52 | -1.38 | air | surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | -5.62 | -2.53 | 1.49 / 70 | surface 11 in the patent |
| 20 | sphere | 6.86 | -0.87 | air | surface 12 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | 5.31 | -1 | 1.7625 / 28.2 | surface 13 in the patent |
| 23 | asphere | -5.12 | -8.58 | air | surface 14 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | -7.77 | -2.75 | 1.5111 / 67 | surface 15 in the patent |
| 26 | sphere | 6 | -0.18 | air | surface 16 in the patent |
| 27 | sphere | 5.46 | -1.47 | 1.7441 / 42.1 | surface 17 in the patent |
| 28 | asphere | 5.65 | -0.46 | air | surface 18 in the patent |
| 29 | sphere | infinity | -1.44 | 1.5477 / 62.8 | surface 19 in the patent |
| 30 | sphere | infinity | -0.8 | air | surface 20 in the patent |
| 31 | sphere | infinity | -0.6 | 1.5163 / 64.1 | surface 21 in the patent |
| 32 | sphere | infinity | -0.5 | air | surface 22 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.3333E-04 | 2.0902E-05 | -1.4698E-06 | 3.8957E-08 |
| 16 | 0 | 3.4834E-04 | 1.2367E-05 | 6.8848E-07 | 7.0789E-08 |
| 23 | 0 | -1.5211E-03 | 5.1273E-05 | -1.1665E-05 | 6.4114E-07 |
| 28 | 0 | -2.5044E-03 | 1.0252E-04 | -4.3124E-06 | 8.6293E-08 |

| term | surface 7 |
|---|---|
| K | 0 |
| x^2 y^0 | -3.689E-04 |
| x^0 y^2 | -1.8472E-04 |
| x^2 y^1 | -1.0527E-05 |
| x^0 y^3 | -5.5679E-06 |
| x^4 y^0 | -3.3904E-07 |
| x^2 y^2 | -8.2321E-07 |
| x^0 y^4 | -2.2205E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0.123 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -0.123 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 0.003 | -45 | 0 | 0 | decenter first |
| 8 | 0 | -0.003 | 45 | 0 | 0 | tilts first |
| 9 | 0 | 0 | -90 | 0 | 0 | decenter first |
| 15 | 0 | -0.066 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 0.019 | 0 | 0 | 0 | decenter first |
| 21 | 0 | 0.005 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 0.042 | 0 | 0 | 0 | decenter first |
| 33 | 0 | -0.03 | 1.744 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.031 | printed | image plane of the table of example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 3 um rms in the middle and 21 um or less at the middle of the four sides of the
  picture, for the full pupil. This tests the whole table together with the shape of the mirror.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used has
  a file of its own: example-8, example-8-wide, example-8-tele. They are the same lens. The patent
  also prints shapes for an object at 300 mm.
- The printed focal length is the one of the lens without the power of the mirror (text.md says so).
  It is 7.68 mm. With the curved mirror the calculated one is 7.910 mm in x and 7.926 mm in y, so it
  is no expected value here.
- The patent lets the light always run along +z and turns the axes by twice the mirror tilt plus 180
  degrees. Here the axes turn by twice the tilt only, as in most programs. So all thicknesses, radii
  and aspheric terms behind the mirror have the opposite sign of the print, and shifts in y too.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here. The
  coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5.
- The text rounds the focal lengths to 4.2, 6.3 and 8.4 mm; the table of the conditions has 4.22,
  6.01 and 7.68 mm, which fits the ray trace better and is used. Lengths are printed with two
  decimals only, so differences near 1 % are expected.
- Some lenses and the image are shifted on purpose by a few hundredths of a mm. The ray along the
  axis does not go through the middle of the picture.
- The half field is calculated from the printed size of the picture sensor and the focal length.
- The entrance pupil diameter is the focal length 7.68 divided by F/3.49.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
