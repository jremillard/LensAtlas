# Laser scanning lens, 4 elements, 1 mm, f/25.5

- lens: US4436383A/embodiment-1
- source: US4436383A
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 25.5
- half_field_deg: 30.4
- wavelength_um: 0.488
- reading: program

## Description

A laser scanning lens by Olympus Optical Co., Ltd. from the patent "F-.theta. lens system". It has 4
elements with spherical surfaces only. The focal length is 1 mm at f/25.5, with a half field of 30.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 488 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.19353 | 0.0204 | 1.75925 | element 1 |
| 2 | -0.16208 | 0.0159 | air |  |
| 3 | -0.16151 | 0.0218 | 1.68718 | element 2 |
| 4 | -1.62215 | 0.0122 | air |  |
| 5 | -1.13249 | 0.0384 | 1.68718 | element 3 |
| 6 | -0.28925 | 0.0039 | air |  |
| 7 | -5.10443 | 0.0531 | 1.68718 | element 4 |
| 8 | -0.43119 | 1.226755 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror in front of the lens; its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
