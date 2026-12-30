# Viewfinder, 5 elements, 25 mm

- lens: US4614409A/embodiment-1
- source: US4614409A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Fuji Photo Optical Co., Ltd. from the patent "Finder optical system". It has 5
elements with spherical surfaces only. The focal length is 25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.036 | 1 | 1.8023 / 46.7 | element 1 |
| 2 | 49.712 | 9 | air |  |
| 3 | -23.402 | 4.5 | 1.6204 / 60.3 | element 2 |
| 4 | -17.953 | 0.2 | air |  |
| 5 | 85.324 | 7 | 1.5891 / 61.2 | element 3 |
| 6 | -33.28 | 0.2 | air |  |
| 7 | 31.25 | 7 | 1.6204 / 60.3 | element 4 |
| 8 | -47.438 | 1 | 1.8052 / 25.5 | element 5 |
| 9 | 623.19 | 3 | air |  |
| 10 | infinity | 58 | 1.6825 / 44.5 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 5.7 | 1.575 / 41.3 |  |
| 13 | infinity | 1.020444 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table runs from the eye to the focusing screen. The printed picture size of 6.6 x 8.8 has a
  diagonal of 11 mm, which gives the image height of 5.5.
