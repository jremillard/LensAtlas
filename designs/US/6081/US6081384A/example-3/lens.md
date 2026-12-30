# Reading lens for a color scanner, 8 elements, 69.75 mm

- lens: US6081384A/example-3
- source: US6081384A
- example: TABLES 5 and 6 in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 69.75
- half_field_deg: 9.4
- magnification: -0.693
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Color-corrected and
temperature-compensated lens having an anomalous dispersion glass lens". It has 8 elements with
spherical surfaces only. The focal length is 69.75 mm, with a half field of 9.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 149.194 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.0331.
- Half field: 9.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.42 | 3.2 | 1.51818 / 56.5 | element 1 |
| 2 | 13.07 | 2.21 | air |  |
| 3 | 26.55 | 6.5 | 1.71615 / 53.6 | element 2 |
| 4 | 100.24 | 9.12 | air |  |
| 5 | 62.1 | 2.71 | 1.6254 / 56.8 | element 3 |
| 6 | 16.74 | 7.25 | 1.49845 / 81 | element 4 |
| 7 | -16.74 | 0.3 | air |  |
| 8 | infinity | 2 | 1.54608 / 56.2 | element 5 |
| 9 | 146.61 | 2.8 | air |  |
| 10 | 21.74 | 1.85 | 1.61672 / 43.6 | element 6 |
| 11 | 16.41 | 6.28 | air |  |
| 12 | -16.53 | 1.36 | 1.55099 / 45.5 | element 7 |
| 13 | 37.18 | 3.5 | 1.74794 / 44.5 | element 8 |
| 14 | -35.61 | 101.6098 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.75 | mm | 0.279 | printed | TABLES 5 and 6 in text.md |
| magnification | magnification |  | -0.693 |  | 0.002 | printed | TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is the one that gives the printed magnification of -0.693.
  Object and picture are then 299.9 mm apart; in all nine lenses of the patent it is 300 mm within
  0.5 mm.
- The F-number 10.46 is the effective one, at the picture (FE). At the object this is a numerical
  aperture of 0.693 / (2 x 10.46) = 0.0331.
- The place of the stop is not given in the text.
- One lens is made of plastic (index 1.54608) and has hardly any power. When it warms up it moves
  the focus back, against the lens of anomalous dispersion glass (index 1.49845). The column chi in
  the table holds the temperature behavior of each lens; it is in text.md.
- The radius of surface 1 is printed as 33.42. Used here: 38.42. With it the focal length is 69.72
  (printed 69.75) and object and picture are 299.9 mm apart, as in the other examples, and the
  picture is sharp; with 33.42 these are 63.5 and 273 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
