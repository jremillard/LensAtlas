# Camera lens, 2 elements, 1 mm

- lens: US4525040A/embodiment-3
- source: US4525040A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system for optical recording type
disks". It has 2 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.94. The patent prints the
  numerical aperture, 0.47, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9557 | 0.3783 | 1.76466 / 25.68 | element 1 |
| 2 | 1.9293 | 0.0217 | air |  |
| 3 | 0.8108 | 0.3804 | 1.51032 / 64.15 | element 2 |
| 4 | -21.7391 | 0.569641 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.12 | mm | 0.017 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.54 | mm | 0.0123 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
