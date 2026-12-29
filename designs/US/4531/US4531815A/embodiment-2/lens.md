# Optical disc lens or collimator, 3 elements, 1 mm

- lens: US4531815A/embodiment-2
- source: US4531815A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.5
- half_field_deg: not given
- wavelength_um: 0.78
- reading: program

## Description

An optical disc lens or collimator by Nippon Kogaku K. K. from the patent "Objective lens". It has 3
elements with spherical surfaces only. The focal length is 1 mm, with a numerical aperture of 0.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.78 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1. The patent prints the
  numerical aperture, 0.5, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6091 | 0.1954 | 1.7836 / 40.98 | element 1 |
| 2 | -16.0948 | 0.2183 | air |  |
| 3 | -1.2654 | 0.1264 | 1.7836 / 40.98 | element 2 |
| 4 | -2.3886 | 0.046 | air |  |
| 5 | 0.9011 | 0.2873 | 1.7836 / 40.98 | element 3 |
| 6 | infinity | 0.654423 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The working distance w = 0.484 and the cover glass, t = 0.253 thick with an index of 1.4855. They
  agree with the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
