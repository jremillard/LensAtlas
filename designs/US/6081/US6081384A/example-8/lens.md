# Reading lens for a color scanner, 8 elements, 68.51 mm

- lens: US6081384A/example-8
- source: US6081384A
- example: TABLES 15 and 16 in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 68.51
- half_field_deg: 9.8
- magnification: -0.693
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Color-corrected and
temperature-compensated lens having an anomalous dispersion glass lens". It has 8 elements with
spherical surfaces only. The focal length is 68.51 mm, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 147.375 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.0331.
- Half field: 9.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4 | 1.5 | 1.51818 / 56.5 | element 1 |
| 2 | 12.48 | 1.62 | air |  |
| 3 | 19.75 | 3.5 | 1.71615 / 53.6 | element 2 |
| 4 | 46.22 | 11.38 | air |  |
| 5 | 92.95 | 1.41 | 1.6254 / 56.8 | element 3 |
| 6 | 18.43 | 9.13 | 1.49845 / 81 | element 4 |
| 7 | -15.94 | 2.75 | air |  |
| 8 | -146.2 | 2 | 1.61672 / 43.6 | element 5 |
| 9 | -83.27 | 3 | air |  |
| 10 | -15.83 | 1.35 | 1.512 / 63.4 | element 6 |
| 11 | 21.61 | 4.21 | 1.57098 / 70.9 | element 7 |
| 12 | -25.62 | 10 | air |  |
| 13 | 219.88 | 2 | 1.54608 / 56.2 | element 8 |
| 14 | 37.88 | 98.9319 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.51 | mm | 0.274 | printed | TABLES 15 and 16 in text.md |
| magnification | magnification |  | -0.693 |  | 0.002 | printed | TABLE 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is the one that gives the printed magnification of -0.693.
  Object and picture are then 300.2 mm apart; in all nine lenses of the patent it is 300 mm within
  0.5 mm.
- The F-number 10.46 is the effective one, at the picture (FE). At the object this is a numerical
  aperture of 0.693 / (2 x 10.46) = 0.0331.
- The place of the stop is not given in the text.
- One lens is made of plastic (index 1.54608) and has hardly any power. When it warms up it moves
  the focus back, against the lens of anomalous dispersion glass (index 1.49845). The column chi in
  the table holds the temperature behavior of each lens; it is in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
