# Quintuplet, f/10, corrected for four or five colors

- lens: US4790637A/fig-34
- source: US4790637A
- example: FIG. 34, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 10.0
- wavelength_um: 0.5461
- reading: AI

## Description

One of the lenses of a Lockheed patent about the choice of glasses. With the right pair of glasses
the same focus is reached at three, four or five wavelengths instead of two. A simple lens to show
the method.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.425 | 0.015 | 1.53019 / 76.57 | Schott PK51 |
| 2 | -0.749 | 0.008 | air |  |
| 3 | -0.369 | 0.012 | 1.69669 / 51.28 | Schott LAK20 |
| 4 | 0.416 | 0.015 | 1.53019 / 76.57 | Schott PK51 |
| 5 | -0.385 | 0.001 | air |  |
| 6 | 0.546 | 0.015 | 1.61669 / 44.07 | Schott KZFSN4 |
| 7 | -0.17 | 0.012 | 1.59487 / 48.29 | Schott KZFS6 |
| 8 | 0.434 | 0.9334311 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | text about FIG. 34 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has all lengths as fractions of the focal length, with three decimals. So the lens here
  has the focal length 1. For the 1000 mm of the text multiply everything by 1000.
- The remarks have the names of the glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
