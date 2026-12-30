# Optical disc lens of a cemented pair and 2 single lenses

- lens: US4753524A/example-7
- source: US4753524A
- example: Example 7, in text.md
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
| 1 | 1.3465 | 0.1826 | 1.61800 / 63.4 |  |
| 2 | -1.0557 | 0.1189 | 1.76182 / 26.6 |  |
| 3 | -9.6129 | 0.9436 | air |  |
| 4 | 0.4711 | 0.2632 | 1.57099 / 50.8 |  |
| 5 | -2.5348 | 0.0084 | air |  |
| 6 | -1.3349 | 0.1368 | 1.805181 / 25.4 |  |
| 7 | -3.0344 | 0.2848252 | air |  |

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
  index taken from the Abbe number, the focal length is 0.999. The patent prints 1.
- The aberration curves of the patent include a cover glass, whose thickness is not printed. It is
  left out here, and the last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
