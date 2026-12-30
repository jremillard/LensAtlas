# Endoscope objective, 3 elements, 0.5 mm

- lens: US7027231B2/embodiment-1
- source: US7027231B2
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fujinon Corporation from the patent "Endoscope objective lens". It has 3
elements with spherical surfaces only. The focal length is 0.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.093 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.275 | 1.9068 / 21.2 | element 1 |
| 2 | 1.1 | 0.186 | air |  |
| 3 | infinity | 0.55 | 1.883 / 40.9 | element 2 |
| 4 | -0.62 | 0.192 | air |  |
| 5 | 1.237 | 1.1506 | 1.883 / 40.9 | element 3 |
| 6 | infinity | -0.024619 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
