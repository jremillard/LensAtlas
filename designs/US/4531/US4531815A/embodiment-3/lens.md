# Camera lens, 3 elements, 1 mm

- lens: US4531815A/embodiment-3
- source: US4531815A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Objective lens". It has 3 elements with
spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1. The patent prints the
  numerical aperture, 0.5, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4302 | 0.2299 | 1.7928 / 39.59 | element 1 |
| 2 | 24.4565 | 0.2069 | air |  |
| 3 | -1.4711 | 0.1494 | 1.7928 / 39.59 | element 2 |
| 4 | -2.6957 | 0.02 | air |  |
| 5 | 0.8332 | 0.262 | 1.7928 / 39.59 | element 3 |
| 6 | 5.7482 | 0.647972 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
