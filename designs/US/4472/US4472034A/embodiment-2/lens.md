# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4472034A/embodiment-2
- source: US4472034A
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
- wavelength_um: 0.78
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Optical read-out
lens system for optically recorded disks". It has 4 elements with spherical surfaces only. The focal
length is 1 mm, with a numerical aperture of 0.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.78 um. The Abbe number is that of the d line (587.6 nm).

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
| 1 | -0.8736 | 0.3334 | 1.57219 / 40.75 | element 1 |
| 2 | -1.8118 | 0.0222 | air |  |
| 3 | infinity | 0.3578 | 1.74404 / 26.52 | element 2 |
| 4 | -2.2682 | 0.0222 | air |  |
| 5 | 2.2682 | 0.3578 | 1.74404 / 26.52 | element 3 |
| 6 | infinity | 0.0222 | air |  |
| 7 | 1.1513 | 0.3399 | 1.76587 / 25.68 | element 4 |
| 8 | 2.9659 | 0.856163 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.856 | mm | 0.00342 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The cover glass, t = 0.2667 thick with an index of 1.4886 at 780 nm. The printed working distance
  is the focus without it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
