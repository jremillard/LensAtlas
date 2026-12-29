# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4484802A/embodiment-2
- source: US4484802A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.6
- half_field_deg: not given
- wavelength_um: 0.8
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Optical read-out
lens system for optically recorded disks". It has 4 elements with spherical surfaces only. The focal
length is 1 mm, with a numerical aperture of 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.8 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.2. The patent prints the
  numerical aperture, 0.6, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6266 | 0.3552 | 1.76307 / 25.71 | element 1 |
| 2 | infinity | 0.0888 | air |  |
| 3 | -2.0974 | 0.1776 | 1.76307 / 25.71 | element 2 |
| 4 | infinity | 0.4883 | air |  |
| 5 | 2.9034 | 0.2886 | 1.76307 / 25.71 | element 3 |
| 6 | -4.9245 | 0.0222 | air |  |
| 7 | 0.7913 | 0.2886 | 1.76307 / 25.71 | element 4 |
| 8 | 2.6786 | 0.515806 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The working distance WD = 0.2949 and the cover glass, t = 0.333 thick with an index of 1.50974 at
  800 nm. They agree with the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
