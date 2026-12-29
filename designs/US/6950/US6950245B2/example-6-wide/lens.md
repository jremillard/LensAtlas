# Camera lens with a mirror that changes its shape, 2x zoom, wide end, mirror curved

- lens: US6950245B2/example-6-wide
- source: US6950245B2
- example: example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25.8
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
- Stop: surface 8.
- Entrance pupil diameter 1.453.
- Fields, field angle in deg as (x, y): (0, 0), (25.8, 0), (0, 19.9), (0, -19.9).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 38.6526 | 1 | 1.78472 / 25.68 | surface 1 in the patent |
| 2 | sphere | 461.7859 | 6.1659 | air | surface 2 in the patent |
| 3 | sphere | -36.1451 | 0.5 | 1.883 / 40.76 | surface 3 in the patent |
| 4 | asphere | 11.4585 | 8.8769 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent, variable mirror |
| 7 | coordinate break |  | -10.7424 |  |  |
| 8 | sphere | infinity | -0.0027 | air | surface 6 in the patent, stop |
| 9 | asphere | -10.1952 | -1.5 | 1.58913 / 61.14 | surface 7 in the patent |
| 10 | sphere | 34.1279 | -0.3 | air | surface 8 in the patent |
| 11 | sphere | -5.3258 | -2.3195 | 1.497 / 81.54 | surface 9 in the patent |
| 12 | sphere | 7.5448 | -0.3339 | air | surface 10 in the patent |
| 13 | sphere | -8.8035 | -1.1293 | 1.51633 / 64.14 | surface 11 in the patent |
| 14 | sphere | -6.4876 | -0.6 | air | surface 12 in the patent |
| 15 | sphere | 7.6045 | -0.4822 | 1.78472 / 25.68 | surface 13 in the patent |
| 16 | asphere | -3.0814 | -0.9446 | air | surface 14 in the patent |
| 17 | sphere | -5.7683 | -2 | 1.58913 / 61.14 | surface 15 in the patent |
| 18 | asphere | 4.6546 | -0.6335 | air | surface 16 in the patent |
| 19 | sphere | infinity | -1.44 | 1.54771 / 62.84 | surface 17 in the patent |
| 20 | sphere | infinity | -0.1 | air | surface 18 in the patent |
| 21 | sphere | infinity | -0.6 | 1.51633 / 64.14 | surface 19 in the patent |
| 22 | sphere | infinity | -0.1 | air | surface 20 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.9475E-04 | 1.831E-05 | -7.0474E-07 | 9.4977E-09 |
| 9 | 0 | 1.0958E-03 | 2.7608E-05 | 7.8979E-06 | -6.5162E-07 |
| 16 | 0 | -8.6123E-09 | -6.8144E-09 | -1.3393E-05 | -1.8978E-05 |
| 18 | 0 | -8.5517E-03 | 3.8898E-04 | -1.2459E-05 | 2.2448E-11 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^2 y^0 | -9.8421E-04 |
| x^0 y^2 | -4.2911E-04 |
| x^2 y^1 | -1.5966E-05 |
| x^0 y^3 | -5.2103E-06 |
| x^4 y^0 | 2.8086E-05 |
| x^2 y^2 | 2.0309E-05 |
| x^0 y^4 | 4.0156E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.033 | printed | image plane of the table of example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 2 um rms in the middle and 5 um or less at the middle of the four sides of the
  picture, for the full pupil. This tests the whole table together with the shape of the mirror.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used has
  a file of its own: example-6, example-6-wide, example-6-tele. They are the same lens. The patent
  also prints shapes for an object at 300 mm.
- The printed focal length is the one of the lens without the power of the mirror (text.md says so).
  It is 4.13419 mm. With the curved mirror the calculated one is 4.191 mm in x and 4.184 mm in y, so
  it is no expected value here.
- The patent lets the light always run along +z and turns the axes by twice the mirror tilt plus 180
  degrees. Here the axes turn by twice the tilt only, as in most programs. So all thicknesses, radii
  and aspheric terms behind the mirror have the opposite sign of the print, and shifts in y too.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here. The
  coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5.
- The text says that the picture sensor is tilted by 23 minutes of arc. The table does not have this
  tilt, and it is left out.
- The half field is calculated from the printed size of the picture sensor and the focal length.
- The entrance pupil diameter is the focal length 4.13419 divided by F/2.8449.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
