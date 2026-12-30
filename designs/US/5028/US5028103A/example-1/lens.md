# Laser scanning lens, 2 elements, 206 mm

- lens: US5028103A/example-1
- source: US5028103A
- example: First numerical example, Table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 206
- half_field_deg: 15.5
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of two lenses. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 15.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.1048 | 5.8174 | 1.51072 |  |
| 2 | 2134.0776 | 16.8034 | air |  |
| 3 | -5942.5232 | 12.3456 | 1.78569 |  |
| 4 | -87.447 | 236.0513 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 206 | mm | 0.824 | printed | data of First numerical example, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all lengths as multiples of the focal length. They were multiplied by 206 mm,
  the focal length the text names for A4 paper.
- The patent prints the distance from the polygon center to the drum as a multiple of the focal
  length, not the distance from the mirror to the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
