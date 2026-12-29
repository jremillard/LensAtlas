# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4101204A/embodiment-5
- source: US4101204A
- example: Embodiment 5, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Medium
magnification objective for video disks". It has 4 elements with spherical surfaces only. The focal
length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9. The patent prints the
  numerical aperture, 0.45, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.0936 | 0.593 | 1.7561 / 26.6 | element 1 |
| 2 | -0.9635 | 0.174 | air |  |
| 3 | -13.7056 | 0.503 | 1.6166 / 36.3 | element 2 |
| 4 | -2.0513 | 0.322 | air |  |
| 5 | 2.4599 | 0.278 | 1.6166 / 36.3 | element 3 |
| 6 | -4.9906 | 0.271 | air |  |
| 7 | 1.0123 | 0.361 | 1.7561 / 26.6 | element 4 |
| 8 | 0.7078 | 0.28873 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.616 | mm | 0.0289 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -6.359 | mm | 0.0509 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
