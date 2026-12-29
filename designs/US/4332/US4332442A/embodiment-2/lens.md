# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4332442A/embodiment-2
- source: US4332442A
- example: Embodiment 2, in text.md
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

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 4 elements with spherical surfaces only. The focal length is 1
mm.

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
| 1 | 2.0547 | 0.23 | 1.4902 / 57.8 | element 1 |
| 2 | -2.2681 | 0.0575 | air |  |
| 3 | -1.2145 | 0.322 | 1.4902 / 57.8 | element 2 |
| 4 | -2.2457 | 0.8165 | air |  |
| 5 | 1.2677 | 0.23 | 1.4902 / 57.8 | element 3 |
| 6 | -3.7974 | 0.0115 | air |  |
| 7 | 0.5727 | 0.138 | 1.4902 / 57.8 | element 4 |
| 8 | 1.7107 | 0.505727 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.238 | mm | 0.0179 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.013 | mm | 0.0481 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.968 | mm | 0.0157 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.689 | mm | 0.0135 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The magnification of -1/18.5, the working distance WD = 0.46 and the cover glass, t = 0.15 thick
  with an index of 1.50. They agree with the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
