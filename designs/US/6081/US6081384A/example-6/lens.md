# Reading lens for a color scanner, 8 elements, 68.74 mm

- lens: US6081384A/example-6
- source: US6081384A
- example: TABLES 11 and 12 in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 68.74
- half_field_deg: 10.1
- magnification: -0.693
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Color-corrected and
temperature-compensated lens having an anomalous dispersion glass lens". It has 8 elements with
spherical surfaces only. The focal length is 68.74 mm, with a half field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 140.849 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.0331.
- Half field: 10.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 2 | 1.54608 / 56.2 | element 1 |
| 2 | 62.93 | 2 | air |  |
| 3 | 40 | 1.5 | 1.51818 / 56.5 | element 2 |
| 4 | 13.9 | 2.69 | air |  |
| 5 | 29.23 | 6 | 1.71615 / 53.6 | element 3 |
| 6 | 2297.58 | 9.72 | air |  |
| 7 | 79.33 | 2.01 | 1.6254 / 56.8 | element 4 |
| 8 | 17.31 | 7.55 | 1.49845 / 81 | element 5 |
| 9 | -17.31 | 2.75 | air |  |
| 10 | 23.51 | 3.46 | 1.61672 / 43.6 | element 6 |
| 11 | 17.45 | 3 | air |  |
| 12 | -17.57 | 1.36 | 1.512 / 63.4 | element 7 |
| 13 | 28.08 | 3.5 | 1.57098 / 70.9 | element 8 |
| 14 | -32.94 | 111.7434 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.74 | mm | 0.275 | printed | TABLES 11 and 12 in text.md |
| magnification | magnification |  | -0.693 |  | 0.002 | printed | TABLE 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is the one that gives the printed magnification of -0.693.
  Object and picture are then 300.1 mm apart; in all nine lenses of the patent it is 300 mm within
  0.5 mm.
- The F-number 10.46 is the effective one, at the picture (FE). At the object this is a numerical
  aperture of 0.693 / (2 x 10.46) = 0.0331.
- The place of the stop is not given in the text.
- One lens is made of plastic (index 1.54608) and has hardly any power. When it warms up it moves
  the focus back, against the lens of anomalous dispersion glass (index 1.49845). The column chi in
  the table holds the temperature behavior of each lens; it is in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
