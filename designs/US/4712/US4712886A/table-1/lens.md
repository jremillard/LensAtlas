# Air-spaced doublet for visible and near-infrared light, F/15

- lens: US4712886A/table-1
- source: US4712886A
- example: Table I, in text.md
- type: telescope and collimator lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 15
- wavelength_um: 0.54607
- reading: AI

## Description

A doublet of calcium fluoride and an infrared glass, by Lockheed. It brings visible light and
near-infrared light up to 2.5 µm to one focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- The patent gives lengths as parts of the focal length. They were multiplied by 100 here, so the
  focal length is 100 mm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.92 | 0.75 | 1.4350/95.06 | calcium fluoride |
| 2 | -26.52 | 0.025 | air |  |
| 3 | -27.82 | 0.5 | 1.5915/54.8 | infrared glass IRGN6 |
| 4 | -85.12 | 99.38912 | air |  |

Materials are index / Abbe number, both for the green e line (0.5461 µm), as printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | definition: the table is in units of the focal length |
| bf | distance of the focal surface from the last surface |  | 99.43 | mm | 0.1 | printed | text: approximately 0.9943 f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
