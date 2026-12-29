# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4240704A/embodiment-3
- source: US4240704A
- example: Embodiment 3, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.5
- half_field_deg: not given
- wavelength_um: 0.6328
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Objective for video
disks". It has 4 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.6328 um. The Abbe number is that of the d line (587.6 nm).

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
| 1 | 1.8687 | 0.3494 | 1.51462 / 64.15 | element 1 |
| 2 | -1.1377 | 0.1035 | air |  |
| 3 | -0.9254 | 0.141 | 1.73541 / 27.79 | element 2 |
| 4 | -3.2337 | 0.41 | air |  |
| 5 | 1.3658 | 0.3547 | 1.51462 / 64.15 | element 3 |
| 6 | -3.0675 | 0.4007 | air |  |
| 7 | 0.5507 | 0.3189 | 1.51462 / 64.15 | element 4 |
| 8 | infinity | 0.204281 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The magnification of 1/20 and the working distance of 0.1712 to the cover glass of the disk. The
  thickness and index of the glass are not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
