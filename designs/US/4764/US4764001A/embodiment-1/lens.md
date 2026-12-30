# Endoscope objective, 6 elements, 1 mm

- lens: US4764001A/embodiment-1
- source: US4764001A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Retrofocus-type objective for
an endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6667 | 0.1994 | 1.51633 / 64.15 | element 1 |
| 2 | 0.3493 | 0.4274 | air |  |
| 3 | infinity | 0.1083 | air | stop |
| 4 | -1.0188 | 0.4387 | 1.51633 / 64.15 | element 2 |
| 5 | -0.6439 | 0.1673 | air |  |
| 6 | 2.9248 | 1.1453 | 1.51633 / 64.15 | element 3 |
| 7 | -2.0177 | 0.1766 | air |  |
| 8 | 1.4803 | 1.2137 | 1.51633 / 64.15 | element 4 |
| 9 | -1.0849 | 0.7123 | 1.84666 / 23.78 | element 5 |
| 10 | 5.3578 | 0.7729 | air |  |
| 11 | 3.6279 | 0.4217 | 1.51633 / 64.15 | element 6 |
| 12 | infinity | -0.569626 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
