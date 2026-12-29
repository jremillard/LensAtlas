# Petzval lens, f/2, corrected for three colors

- lens: US4790637A/fig-29
- source: US4790637A
- example: FIG. 29, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.0
- half_field_deg: 2.1
- wavelength_um: 0.5461
- reading: AI

## Description

One of the lenses of a Lockheed patent about the choice of glasses. With the right pair of glasses
the same focus is reached at three, four or five wavelengths instead of two. A Petzval lens: two
groups far from each other and a small negative lens near the image that flattens the field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.066 | 0.094 | 1.48794 / 84.07 | Schott FK51 |
| 2 | -1.933 | 0.156 | air |  |
| 3 | 4.568 | 0.087 | 1.48794 / 84.07 | Schott FK51 |
| 4 | -1.026 | 0.004 | air |  |
| 5 | -0.991 | 0.037 | 1.6998 / 55.19 | Schott LAKN14 |
| 6 | 24.483 | 0.033 | air |  |
| 7 | -1.339 | 0.037 | 1.6998 / 55.19 | Schott LAKN14 |
| 8 | 63.427 | 0.001 | air |  |
| 9 | 0.85 | 0.087 | 1.48794 / 84.07 | Schott FK51 |
| 10 | -5.545 | 0.873 | air |  |
| 11 | 0.422 | 0.05 | 1.48794 / 84.07 | Schott FK51 |
| 12 | -0.555 | 0.01 | air |  |
| 13 | -0.473 | 0.025 | 1.6998 / 55.19 | Schott LAKN14 |
| 14 | -5.724 | 0.032 | air |  |
| 15 | -2.021 | 0.025 | 1.6998 / 55.19 | Schott LAKN14 |
| 16 | 0.969 | 0.001 | air |  |
| 17 | 0.34 | 0.05 | 1.48794 / 84.07 | Schott FK51 |
| 18 | -0.798 | 0.249 | air |  |
| 19 | -0.252 | 0.025 | 1.6998 | Schott LAKN14 |
| 20 | 5.189 | 0.01563094 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | text about FIG. 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has all lengths as fractions of the focal length, with three decimals. So the lens here
  has the focal length 1. For the 1000 mm of the text multiply everything by 1000.
- The remarks have the names of the glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
