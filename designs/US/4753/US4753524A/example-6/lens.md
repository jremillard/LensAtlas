# Optical disc lens of a cemented pair and 2 single lenses

- lens: US4753524A/example-6
- source: US4753524A
- example: Example 6, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Reads or writes an optical disc. It keeps its focus when the wavelength of the laser diode or the
temperature changes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9745 | 0.2391 | 1.48749 / 70.2 |  |
| 2 | -0.7939 | 0.2632 | 1.80518 / 25.4 |  |
| 3 | -2.8116 | 0.4103 | air |  |
| 4 | 0.5906 | 0.2632 | 1.48749 / 70.2 |  |
| 5 | -1.0826 | 0.1622 | air |  |
| 6 | -0.4663 | 0.1158 | 1.805181 / 25.4 |  |
| 7 | -0.6962 | 0.3181269 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0105 | printed | text before the examples |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The indexes are those of the yellow d line. For the light of a laser diode (780 nm), with the
  index taken from the Abbe number, the focal length is 0.998. The patent prints 1.
- The aberration curves of the patent include a cover glass, whose thickness is not printed. It is
  left out here, and the last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
