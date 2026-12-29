# Cemented doublet, f/10, corrected for three colors

- lens: US4790637A/fig-9
- source: US4790637A
- example: FIG. 9, in text.md
- type: optical disc lens or collimator
- elements: 2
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
| 1 | 0.421 | 0.016 | 1.48794 / 84.07 | Schott FK51 |
| 2 | -0.215 | 0.009 | 1.5072 / 59.34 | Schott K51 |
| 3 | 7.034 | 0.9813505 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | text about FIG. 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has all lengths as fractions of the focal length, with three decimals. So the lens here
  has the focal length 1. Multiply everything by the wanted focal length.
- The remarks have the names of the glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
