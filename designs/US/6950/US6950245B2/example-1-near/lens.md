# Camera lens with a mirror that changes its shape, two lenses in front, focused at 199 mm, mirror curved

- lens: US6950245B2/example-1-near
- source: US6950245B2
- example: example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 20.7
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for digital cameras and phones, by Olympus. A thin mirror folds the light by about 90
degrees. Voltages bend it, and this focuses the lens, so nothing has to move. This file has the lens
focused at 199 mm, mirror curved.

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

- Object at a distance of 199 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: not given in the text. Use 1.261. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (20.7, 0), (0, 26.7), (0, -26.7).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 8.5796 | 0.6288 | 1.48749 / 70.23 | surface 1 in the patent |
| 2 | sphere | 4.8982 | 1.1476 | air | surface 2 in the patent |
| 3 | sphere | 83.0956 | 0.6288 | 1.48749 / 70.23 | surface 3 in the patent |
| 4 | sphere | 5.3732 | 5.6372 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0.0025 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent, variable mirror |
| 8 | coordinate break |  | -0.0025 |  |  |
| 9 | coordinate break |  | -1.987 |  |  |
| 10 | sphere | infinity | -0.786 | air | surface 6 in the patent, stop |
| 11 | sphere | -424.0614 | -3.1156 | 1.6935 / 53.2 | surface 7 in the patent |
| 12 | asphere | 6.9345 | -1.4249 | air | surface 8 in the patent |
| 13 | sphere | -4.0221 | -2.6536 | 1.61272 / 58.72 | surface 9 in the patent |
| 14 | sphere | 12.3981 | -0.598 | 1.80518 / 25.42 | surface 10 in the patent |
| 15 | sphere | -3.1643 | -1.1554 | air | surface 11 in the patent |
| 16 | sphere | -13.7693 | -2.4759 | 1.58913 / 61.28 | surface 12 in the patent |
| 17 | asphere | 4.0663 | -0.4505 | air | surface 13 in the patent |
| 18 | sphere | infinity | -0.786 | 1.51633 / 64.14 | surface 14 in the patent |
| 19 | sphere | infinity | -1.0139 | 1.54771 / 62.84 | surface 15 in the patent |
| 20 | sphere | infinity | -0.6288 | air | surface 16 in the patent |
| 21 | sphere | infinity | -0.5895 | 1.51633 / 64.14 | surface 17 in the patent |
| 22 | sphere | infinity | -0.9039 | air | surface 18 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -5.0512E-04 | -2.3242E-05 | -8.5974E-07 | 0 |
| 17 | 0 | -3.2379E-03 | 1.1957E-04 | -1.873E-05 | 1.7278E-06 |

| term | surface 7 |
|---|---|
| K | 0 |
| x^2 y^0 | -3.9974E-04 |
| x^0 y^2 | -2.4073E-04 |
| x^2 y^1 | 1.7387E-05 |
| x^0 y^3 | -1.582E-05 |
| x^4 y^0 | -7.084E-05 |
| x^2 y^2 | -6.7258E-05 |
| x^0 y^4 | -4.3771E-06 |
| x^4 y^1 | 3.3172E-05 |
| x^2 y^3 | 8.622E-06 |
| x^0 y^5 | 1.2993E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -0.0025 | 45 | 0 | 0 | decenter first |
| 8 | 0 | 0.0025 | -45 | 0 | 0 | tilts first |
| 9 | 0 | 0 | 90 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.038 | printed | image plane of the table of example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 3 um rms in the middle and 2 um or less at the middle of the four sides of the
  picture, for the full pupil. This tests the whole table together with the shape of the mirror.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used has
  a file of its own: example-1, example-1-near. They are the same lens.
- The printed focal length is the one of the lens without the power of the mirror (text.md says so).
  It is 3.53 mm. With the curved mirror the calculated one is 3.537 mm in x and 3.538 mm in y, so it
  is no expected value here.
- The patent lets the light always run along +z and turns the axes by twice the mirror tilt plus 180
  degrees. Here the axes turn by twice the tilt only, as in most programs. So all thicknesses, radii
  and aspheric terms behind the mirror have the opposite sign of the print, and shifts in y too.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here. The
  coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5.
- The pupil is not given. 1.261 mm is F/2.8, the value of Examples 4 and 5; the lens is sharp with
  it.
- The text says that the picture sensor is tilted by 20 minutes of arc. The table does not have this
  tilt, and it is left out.
- The half field is calculated from the printed size of the picture sensor and the focal length.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
