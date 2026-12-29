# Camera lens with a mirror that changes its shape, two lenses in front, focused at 10 m, mirror plane

- lens: US6950245B2/example-2
- source: US6950245B2
- example: example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, asphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 26.8
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for digital cameras and phones, by Olympus. A thin mirror folds the light by about 90
degrees. Voltages bend it, and this focuses the lens, so nothing has to move. This file has the lens
focused at 10 m, mirror plane.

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

- Object at a distance of 10000 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: not given in the text. Use 1.596. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (26.8, 0), (0, 20.7), (0, -20.7).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.2997 | 0.8 | 1.48749 / 70.23 | surface 1 in the patent |
| 2 | sphere | 5.8484 | 1.46 | air | surface 2 in the patent |
| 3 | sphere | 40.6257 | 0.8 | 1.48749 / 70.23 | surface 3 in the patent |
| 4 | sphere | 5.0467 | 4.172 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 0 | mirror | surface 5 in the patent, variable mirror |
| 7 | coordinate break |  | -6.428 |  |  |
| 8 | sphere | infinity | -0.1 | air | surface 6 in the patent, stop |
| 9 | sphere | -402.0057 | -1.6027 | 1.6935 / 53.2 | surface 7 in the patent |
| 10 | asphere | 7.9125 | -2.7316 | air | surface 8 in the patent |
| 11 | sphere | -5.0481 | -3.1457 | 1.61272 / 58.72 | surface 9 in the patent |
| 12 | sphere | 21.24 | -0.7162 | 1.80518 / 25.42 | surface 10 in the patent |
| 13 | sphere | -4.1483 | -1.47 | air | surface 11 in the patent |
| 14 | sphere | -21.3595 | -3.15 | 1.58913 / 61.28 | surface 12 in the patent |
| 15 | asphere | 5.9487 | -0.5731 | air | surface 13 in the patent |
| 16 | sphere | infinity | -1 | 1.51633 / 64.14 | surface 14 in the patent |
| 17 | sphere | infinity | -1.29 | 1.54771 / 62.84 | surface 15 in the patent |
| 18 | sphere | infinity | -0.8 | air | surface 16 in the patent |
| 19 | sphere | infinity | -0.75 | 1.51633 / 64.14 | surface 17 in the patent |
| 20 | sphere | infinity | -1.15 | air | surface 18 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.4528E-04 | -6.9726E-06 | -1.5934E-07 | 0 |
| 15 | 0 | -1.5723E-03 | 3.587E-05 | -3.4713E-06 | 1.9783E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0179 | printed | table of the conditions (537) and of example 2 in text.md |
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.03 | printed | image plane of the table of example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 1 um rms in the middle and 6 um or less at the middle of the four sides of the
  picture, for the full pupil. This tests the whole table together with the shape of the mirror.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used has
  a file of its own: example-2, example-2-near. They are the same lens.
- The printed focal length is the one of the lens without the power of the mirror (text.md says so).
  Here the mirror is plane, so it is the focal length of the whole lens.
- The patent lets the light always run along +z and turns the axes by twice the mirror tilt plus 180
  degrees. Here the axes turn by twice the tilt only, as in most programs. So all thicknesses, radii
  and aspheric terms behind the mirror have the opposite sign of the print, and shifts in y too.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here. The
  coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15, C_17, C_19, C_21 belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4, x^4 y, x^2 y^3, y^5.
- The pupil is not given. 1.596 mm is F/2.8, the value of Examples 4 and 5; the lens is sharp with
  it.
- The text says that the picture sensor is tilted a little. The table does not have this tilt, and
  it is left out.
- The half field is calculated from the printed size of the picture sensor and the focal length.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
