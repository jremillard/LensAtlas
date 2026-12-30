# Laser scanning lens, 3 elements, 137.93 mm

- lens: US4787723A/embodiment-5
- source: US4787723A
- example: Embodiment 5, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 137.93
- f_number: not given
- half_field_deg: 44.7
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Copal Electronics Co., Ltd. from the patent "Ultra-wide angle F-.theta.
lens system". It has 3 elements with spherical surfaces only. The focal length is 137.93 mm, with a
half field of 44.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 44.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air |  |
| 2 | -33.918 | 8.31 | 1.7381 | element 1 |
| 3 | -27.614 | 2.14 | air |  |
| 4 | -27.08 | 6 | 1.5107 | element 2 |
| 5 | -47.573 | 1.08 | air |  |
| 6 | infinity | 10 | 1.7381 | element 3 |
| 7 | -108.174 | 157.504132 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 137.93 | mm | 0.552 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
