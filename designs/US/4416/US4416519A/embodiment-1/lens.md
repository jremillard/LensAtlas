# Optical disc lens or collimator, 3 elements, 1 mm

- lens: US4416519A/embodiment-1
- source: US4416519A
- example: Embodiment 1, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.83
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Objective for video
disks". It has 3 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.83 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.57 | 0.3355 | 1.69981 / 29.51 | element 1 |
| 2 | -4.5434 | 0.053 | air |  |
| 3 | -2.8939 | 0.1395 | 1.74132 / 26.52 | element 2 |
| 4 | -28.71 | 0.0698 | air |  |
| 5 | 0.6472 | 0.307 | 1.763 / 25.68 | element 3 |
| 6 | 1.2643 | 0.589344 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The working distance s = 0.48 and the cover glass, t = 0.3349 thick, without its index.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
