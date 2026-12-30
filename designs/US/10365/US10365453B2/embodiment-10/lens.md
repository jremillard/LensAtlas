# Cemented lens with an elastic layer, 4 elements, -43.37 mm

- lens: US10365453B2/embodiment-10
- source: US10365453B2
- example: Embodiment 10, in text.md
- type: cemented lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -43.37
- wavelength_um: 0.5876
- reading: AI

## Description

A cemented lens with an elastic layer by Canon from the patent "Optical device and optical apparatus
having the same". It has 4 elements with spherical surfaces only. The focal length is -43.37 mm. The
two lenses expand very differently when warm. A thin elastic layer of adhesive between them takes up
the strain, so that the cement does not break.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 333.607 | 4.76 | 1.60311 / 60.6 |  |
| 2 | -61.478 | 1 | 1.63556 / 22.73 |  |
| 3 | -45.844 | 0.01 | 1.53 / 36.0 |  |
| 4 | -46.357 | 1.59 | 1.72825 / 28.5 |  |
| 5 | 32.36 | -43.12699 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -43.37 | mm | 0.173 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layer of adhesive is in the table as an element of its own.
- The table was read by an AI from the text of the patent and traced before it was taken.
