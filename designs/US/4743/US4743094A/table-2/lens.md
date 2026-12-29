# Petzval lens f/7.5 corrected for five wavelengths

- lens: US4743094A/table-2
- source: US4743094A
- example: Table II, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: calcium fluoride, Hoya LAC7
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 7.5
- wavelength_um: 0.54607
- reading: AI

## Description

A lens group of the Petzval type with only two materials, calcium fluoride and a lanthanum crown
glass, by Lockheed. Five wavelengths come to the same focus. In the patent it stands behind a
telescope with two mirrors and makes the first image. The lengths are for a focal length of 100 mm.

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
| 1 | 69.3 | 2.4 | 1.435 / 95.06 |  |
| 2 | -77.06 | 0.39 | air |  |
| 3 | -74.09 | 1.33 | 1.65426 / 58.15 |  |
| 4 | -932.23 | 102.55 | air |  |
| 5 | 21.67 | 2.13 | 1.435 / 95.06 |  |
| 6 | -46.22 | 0.41 | air |  |
| 7 | -86.08 | 1.2 | 1.65426 / 58.15 |  |
| 8 | 91.24 | 21 | air |  |
| 9 | -10.31 | 0.8 | 1.65426 / 58.15 |  |
| 10 | -12.41 | 27.56024 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The f-number of 7.5 is printed for the first focus of the whole telescope. The telescope makes the
  beam parallel in front of this group, so the group itself has the same f-number.
- The patent gives multiples of the focal length. Here the focal length is 100 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
