# Optical disc lens or collimator, 3 elements, 1 mm

- lens: US4258981A/embodiment-3
- source: US4258981A
- example: Embodiment 3, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- half_field_deg: not given
- wavelength_um: 0.6328
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 3 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.6328 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8. The patent prints the
  numerical aperture, 0.4, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6586 | 0.377 | 1.77861 / 25.7 | element 1 |
| 2 | -2.4267 | 0.129 | air |  |
| 3 | -1.0082 | 0.274 | 1.51462 / 64.2 | element 2 |
| 4 | -1.3662 | 0.923 | air |  |
| 5 | 0.5442 | 0.183 | 1.77861 / 25.7 | element 3 |
| 6 | 5.2755 | 0.294447 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 0.7667 | mm | 0.00613 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 1.683 | mm | 0.0135 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The magnification of -1/20 and the working distance W.D. = 0.259 to the cover glass of the disk.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
