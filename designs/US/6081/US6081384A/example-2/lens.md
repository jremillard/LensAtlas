# Reading lens for a color scanner, 8 elements, 69.94 mm

- lens: US6081384A/example-2
- source: US6081384A
- example: TABLES 3 and 4 in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 69.94
- half_field_deg: 9.6
- magnification: -0.693
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Color-corrected and
temperature-compensated lens having an anomalous dispersion glass lens". It has 8 elements with
spherical surfaces only. The focal length is 69.94 mm, with a half field of 9.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 147.214 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.0331.
- Half field: 9.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.2 | 3.2 | 1.51818 / 56.5 | element 1 |
| 2 | 13.43 | 1.92 | air |  |
| 3 | 29.6 | 5.09 | 1.71615 / 53.6 | element 2 |
| 4 | 145.83 | 9.38 | air |  |
| 5 | infinity | 2 | 1.54608 / 56.2 | element 3 |
| 6 | 140.02 | 1 | air |  |
| 7 | 54.4 | 1.95 | 1.6254 / 56.8 | element 4 |
| 8 | 17.24 | 7.55 | 1.49845 / 81 | element 5 |
| 9 | -17.24 | 4.61 | air |  |
| 10 | 24.95 | 2.48 | 1.61672 / 43.6 | element 6 |
| 11 | 17.42 | 5.62 | air |  |
| 12 | -17.56 | 1.36 | 1.55099 / 45.5 | element 7 |
| 13 | 35.55 | 3.3 | 1.74794 / 44.5 | element 8 |
| 14 | -39.27 | 103.654 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.94 | mm | 0.28 | printed | TABLES 3 and 4 in text.md |
| magnification | magnification |  | -0.693 |  | 0.002 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is the one that gives the printed magnification of -0.693.
  Object and picture are then 300.3 mm apart; in all nine lenses of the patent it is 300 mm within
  0.5 mm.
- The F-number 10.46 is the effective one, at the picture (FE). At the object this is a numerical
  aperture of 0.693 / (2 x 10.46) = 0.0331.
- The place of the stop is not given in the text.
- One lens is made of plastic (index 1.54608) and has hardly any power. When it warms up it moves
  the focus back, against the lens of anomalous dispersion glass (index 1.49845). The column chi in
  the table holds the temperature behavior of each lens; it is in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
