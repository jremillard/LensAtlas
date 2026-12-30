# Collimator for an optical disc player, 2 cemented elements, NA 0.24

- lens: US4721373A/embodiment-4
- source: US4721373A
- example: Embodiment 4
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.24
- wavelength_um: 0.78
- reading: AI

## Description

A cemented pair of thick lenses for an optical disc player, by Asahi Kogaku (Pentax). The glasses
are chosen so that the focus stays in place when the laser changes its color or the temperature
rises.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.48.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7575 | 0.6337 | 1.717 / 47.9 | element 1 |
| 2 | -0.3929 | 0.6334 | 1.84666 / 23.9 | element 2 |
| 3 | -1.2465 | 0.3983479 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text before table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes of the table are for the d line. The lens is made for lasers of 780 to 880 nm, where
  glass has a lower index: this makes the focal length longer by some tenths of a percent, up to the
  printed 1.
- Temperature coefficients of the index, in millionths per degree Celsius: -0.4 for element 1 and
  8.9 for element 2.
- Field: the plots reach 1.1 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
