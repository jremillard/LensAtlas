# Optical disc lens or collimator, 3 elements, 1 mm

- lens: US5596452A/embodiment-6
- source: US5596452A
- example: Embodiment 6, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.3
- half_field_deg: not given
- wavelength_um: 0.78
- reading: program

## Description

An optical disc lens or collimator by Fuji Photo Optical Co., Ltd. from the patent "Collimator lens
system". It has 3 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.6. The patent prints the
  numerical aperture, 0.3, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3114 | 0.4327 | 1.63079 | element 1 |
| 2 | -2.3114 | 0.0654 | air |  |
| 3 | -1.0497 | 0.25 | 1.63079 | element 2 |
| 4 | -1.7939 | 0.2423 | air |  |
| 5 | 0.7442 | 0.4327 | 1.63079 | element 3 |
| 6 | infinity | 0.55585 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance contains the window of the laser diode, thickness 0.024. The patent does not
  print its index, so it is not in the table here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
