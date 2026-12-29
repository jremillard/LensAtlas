# Telephoto lens, 5 elements, 10 mm, f/5

- lens: US5175649A/embodiment-6
- source: US5175649A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 5
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements
with spherical surfaces only. The focal length is 10 mm at f/5, with a half field of 11.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.2395 | 1 | 1.6968 / 55.52 | element 1 |
| 2 | 19.1004 | 13.616 | air |  |
| 3 | 15.5237 | 1.6 | 1.79952 / 42.24 | element 2 |
| 4 | -27.6412 | 0.2 | air |  |
| 5 | 6.0233 | 1.9912 | 1.57309 / 42.57 | element 3 |
| 6 | -25.2015 | 3.0292 | 1.80518 / 25.43 | element 4 |
| 7 | 4.1977 | 4.7622 | air |  |
| 8 | 13.9759 | 2.7 | 1.48749 / 70.2 | element 5 |
| 9 | -9.5957 | 3.996 | air |  |
| 10 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 11 | infinity | 1.14993 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 9 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
