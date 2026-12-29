# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4139266A/embodiment-7
- source: US4139266A
- example: Embodiment 7, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.45
- half_field_deg: not given
- wavelength_um: 0.6328
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Medium
magnification objective for video disks". It has 4 elements with spherical surfaces only. The focal
length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.6328 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9. The patent prints the
  numerical aperture, 0.45, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.2994 | 0.7012 | 1.77861 / 25.7 | element 1 |
| 2 | -1.2407 | 0.0501 | air |  |
| 3 | 2.156 | 0.114 | 1.77861 / 25.7 | element 2 |
| 4 | 1.0029 | 0.4989 | air |  |
| 5 | 4.2726 | 0.4967 | 1.77861 / 25.7 | element 3 |
| 6 | -1.4708 | 0.0873 | air |  |
| 7 | 0.9676 | 0.6206 | 1.77861 / 25.7 | element 4 |
| 8 | 0.609 | 0.23337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.517 | mm | 0.0201 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- The magnification of 20 and the distance S = 0.313 to the disk. The table gives 0.284 for an
  object at that magnification.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
