# Petzval lens corrected at five wavelengths, F/7.5

- lens: US4768869A/table-2
- source: US4768869A
- example: Table II, FIG. 1A
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 585.9375
- f_number: 7.5
- wavelength_um: 0.54607
- reading: AI

## Description

From the patent "Catadioptric imaging system" by Lockheed. The five lenses behind the two telescope
mirrors, used as a lens of its own. Only calcium fluoride and the glass Hoya LAC7 are used. The
patent says that this pair brings light of five colors in the visible and near infrared to one
focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 406.054687 | 14.0625 | 1.43500/95.06 | patent surface 4 |
| 2 | -451.523438 | 2.285156 | air | patent surface 5 |
| 3 | -434.121094 | 7.792969 | 1.65426/58.15 | patent surface 6 |
| 4 | -5462.285156 | 600.878906 | air | patent surface 7 |
| 5 | 126.972656 | 12.480469 | 1.43500/95.06 | patent surface 8 |
| 6 | -270.820312 | 2.402344 | air | patent surface 9 |
| 7 | -504.375 | 7.03125 | 1.65426/58.15 | patent surface 10 |
| 8 | 534.609375 | 123.046875 | air | patent surface 11 |
| 9 | -60.410156 | 4.6875 | 1.65426/58.15 | patent surface 12 |
| 10 | -72.714844 | 161.4858 | air | patent surface 13 |

Materials are index / Abbe number. 1.435 is calcium fluoride and 1.65426 is Hoya LAC7.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585.9375 | mm | 2.34375 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all lengths as multiples of the focal length. They are multiplied by 585.938 mm
  here, so that the lenses have the same size as in Table I with a focal length of 100 m, the size
  of the plots.
- Rounding: many lengths are printed with only two or three digits, so the focal length follows from
  them only roughly.
- The table was read by an AI from the text of the patent and traced before it was taken.
