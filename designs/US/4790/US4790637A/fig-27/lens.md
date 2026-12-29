# Petzval lens, f/3.5, corrected for four or five colors

- lens: US4790637A/fig-27
- source: US4790637A
- example: FIG. 27, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.6
- f_number: 3.5
- half_field_deg: 6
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
- Half field: 6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.342 | 0.031 | 1.53019 / 76.57 | Schott PK51 |
| 2 | -0.497 | 0.006 | air |  |
| 3 | -1.19 | 0.02 | 1.65426 / 58.15 | Hoya LAC7 |
| 4 | 1.465 | 0.015 | air |  |
| 5 | -0.299 | 0.02 | 1.65426 / 58.15 | Hoya LAC7 |
| 6 | 0.522 | 0.001 | air |  |
| 7 | 0.35 | 0.028 | 1.53019 / 76.57 | Schott PK51 |
| 8 | -0.438 | 0.274 | air |  |
| 9 | 0.508 | 0.023 | 1.53019 / 76.57 | Schott PK51 |
| 10 | -0.593 | 0.016 | air |  |
| 11 | -0.225 | 0.018 | 1.65426 / 58.15 | Hoya LAC7 |
| 12 | 1.483 | 0.014 | air |  |
| 13 | 0.417 | 0.025 | 1.53019 / 76.57 | Schott PK51 |
| 14 | -0.356 | 0.268 | air |  |
| 15 | -0.241 | 0.013 | 1.65426 / 58.15 | Hoya LAC7 |
| 16 | 2.412 | 0.02615119 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.6 | mm | 0.0024 | printed | text about FIG. 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has all lengths as fractions of the focal length, with three decimals. A focal length of
  1000 mm is meant as the unit, because the printed 600 mm and the table fit only then.
- The remarks have the names of the glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
