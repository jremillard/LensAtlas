# Laser scanning lens, 4 elements, 1 mm, f/19.7

- lens: US4436383A/embodiment-2
- source: US4436383A
- example: Embodiment 2, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 19.7
- half_field_deg: 30.1
- wavelength_um: 0.6327999999999999
- reading: program

## Description

A laser scanning lens by Olympus Optical Co., Ltd. from the patent "F-.theta. lens system". It has 4
elements with spherical surfaces only. The focal length is 1 mm at f/19.7, with a half field of 30.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.20722 | 0.0203 | 1.75606 | element 1 |
| 2 | -0.17688 | 0.0159 | air |  |
| 3 | -0.17713 | 0.024 | 1.75606 | element 2 |
| 4 | -1.14172 | 0.0122 | air |  |
| 5 | -1.025 | 0.0484 | 1.75606 | element 3 |
| 6 | -0.27402 | 0.0041 | air |  |
| 7 | 403.52558 | 0.0522 | 1.75606 | element 4 |
| 8 | -0.69286 | 1.227606 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror in front of the lens; its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
