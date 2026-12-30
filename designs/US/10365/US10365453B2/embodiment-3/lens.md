# Cemented lens with an elastic layer, 3 elements, -34.25 mm

- lens: US10365453B2/embodiment-3
- source: US10365453B2
- example: Embodiment 3, in text.md
- type: cemented lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -34.25
- wavelength_um: 0.5876
- reading: AI

## Description

A cemented lens with an elastic layer by Canon from the patent "Optical device and optical apparatus
having the same". It has 3 elements with spherical surfaces only. The focal length is -34.25 mm. The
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
| 1 | -18.22 | 3.7 | 1.43875 / 94.9 |  |
| 2 | -16.423 | 0.015 | 1.5 / 45.0 |  |
| 3 | -16.5 | 1.65 | 1.84666 / 23.8 |  |
| 4 | -44.3 | -37.9218 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -34.25 | mm | 0.137 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layer of adhesive is in the table as an element of its own.
- The table was read by an AI from the text of the patent and traced before it was taken.
