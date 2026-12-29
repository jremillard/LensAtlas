# Collimator, f/10, corrected for four or five colors

- lens: US4790637A/fig-18
- source: US4790637A
- example: FIG. 18, in text.md
- type: optical disc lens or collimator
- elements: 4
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
the same focus is reached at three, four or five wavelengths instead of two. A collimator, a lens
that makes parallel light from a point, or the other way round.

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
| 1 | 1.244 | 0.015 | 1.4577 / 90.32 | Hoya FCD10 |
| 2 | -0.381 | 0.01 | air |  |
| 3 | -0.381 | 0.009 | 1.69979 / 55.31 | Ohara LAK14 |
| 4 | -0.542 | 0.002 | air |  |
| 5 | -0.539 | 0.009 | 1.69979 / 55.31 | Ohara LAK14 |
| 6 | -3.845 | 0.0005 | air |  |
| 7 | 0.715 | 0.015 | 1.4577 / 90.32 | Hoya FCD10 |
| 8 | -1.025 | 0.9739434 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | text about FIG. 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has all lengths as fractions of the focal length, with three decimals. So the lens here
  has the focal length 1. Multiply everything by the wanted focal length.
- The remarks have the names of the glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
