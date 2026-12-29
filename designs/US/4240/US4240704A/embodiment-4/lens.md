# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4240704A/embodiment-4
- source: US4240704A
- example: Embodiment 4, in text.md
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
| 1 | 2.1821 | 0.3426 | 1.51462 / 64.15 | element 1 |
| 2 | -0.9996 | 0.0228 | air |  |
| 3 | -0.9613 | 0.134 | 1.73541 / 27.79 | element 2 |
| 4 | -2.763 | 0.4797 | air |  |
| 5 | 1.234 | 0.3596 | 1.51462 / 64.15 | element 3 |
| 6 | -206.7782 | 0.4017 | air |  |
| 7 | 0.541 | 0.3343 | 1.51462 / 64.15 | element 4 |
| 8 | infinity | 0.20362 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- The magnification of 1/20 and the working distance of 0.1713 to the cover glass of the disk. The
  thickness and index of the glass are not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
