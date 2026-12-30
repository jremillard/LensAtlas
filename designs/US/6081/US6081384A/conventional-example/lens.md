# Reading lens for a color scanner, 7 elements, 69.56 mm

- lens: US6081384A/conventional-example
- source: US6081384A
- example: TABLES 17 and 18 in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 69.56
- half_field_deg: 9.6
- magnification: -0.693
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Color-corrected and
temperature-compensated lens having an anomalous dispersion glass lens". It has 7 elements with
spherical surfaces only. The focal length is 69.56 mm, with a half field of 9.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 146.971 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.0331.
- Half field: 9.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.29 | 3.2 | 1.51818 / 56.5 | element 1 |
| 2 | 13.4 | 2.18 | air |  |
| 3 | 26.61 | 6 | 1.71615 / 53.6 | element 2 |
| 4 | 79.12 | 11.3 | air |  |
| 5 | 68.38 | 2.01 | 1.6254 / 56.8 | element 3 |
| 6 | 17.36 | 7.55 | 1.49845 / 81 | element 4 |
| 7 | -17.36 | 3.5 | air |  |
| 8 | 29.5 | 3.44 | 1.61672 / 43.6 | element 5 |
| 9 | 20.54 | 5.12 | air |  |
| 10 | -17.25 | 1.36 | 1.55098 / 45.5 | element 6 |
| 11 | 57.85 | 3.3 | 1.74794 / 44.5 | element 7 |
| 12 | -38.1 | 104.0805 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.56 | mm | 0.278 | printed | TABLES 17 and 18 in text.md |
| magnification | magnification |  | -0.693 |  | 0.002 | printed | TABLE 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is the one that gives the printed magnification of -0.693.
  Object and picture are then 300.0 mm apart; in all nine lenses of the patent it is 300 mm within
  0.5 mm.
- The F-number 10.46 is the effective one, at the picture (FE). At the object this is a numerical
  aperture of 0.693 / (2 x 10.46) = 0.0331.
- The place of the stop is not given in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
