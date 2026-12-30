# Cemented lens with an elastic layer, 3 elements, 1130.81 mm

- lens: US10365453B2/embodiment-2
- source: US10365453B2
- example: Embodiment 2, in text.md
- type: cemented lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1130.81
- wavelength_um: 0.5876
- reading: AI

## Description

A cemented lens with an elastic layer by Canon from the patent "Optical device and optical apparatus
having the same". It has 3 elements with spherical surfaces only. The focal length is 1130.81 mm.
The two lenses expand very differently when warm. A thin elastic layer of adhesive between them
takes up the strain, so that the cement does not break.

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
| 1 | 90.6 | 14.85 | 1.497 / 81.5 |  |
| 2 | -190.74 | 0.02 | 1.56 / 34.0 |  |
| 3 | -191.2 | 3.9 | 1.7725 / 49.6 |  |
| 4 | 223.4 | 1058.94 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1130.81 | mm | 4.52 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layer of adhesive is in the table as an element of its own.
- Surface 3: the table prints the radius 191.200. The sign is wrong: with -191.200 the printed focal
  length of the whole (1130.81 mm) and those of the single lenses (-143818.76 and -132.82 mm)
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
