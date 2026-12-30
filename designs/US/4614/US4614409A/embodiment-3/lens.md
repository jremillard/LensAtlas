# Viewfinder, 6 elements, 25 mm

- lens: US4614409A/embodiment-3
- source: US4614409A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 6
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

A viewfinder by Fuji Photo Optical Co., Ltd. from the patent "Finder optical system". It has 6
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
| 1 | -18.18 | 2.5 | 1.8052 / 25.5 | element 1 |
| 2 | -17.376 | 0.75 | 1.8023 / 46.7 | element 2 |
| 3 | 454.545 | 12 | air |  |
| 4 | -31.466 | 4 | 1.5891 / 61.2 | element 3 |
| 5 | -21.21 | 0.2 | air |  |
| 6 | 55.654 | 1 | 1.8052 / 25.5 | element 4 |
| 7 | 26.548 | 10 | 1.6204 / 60.3 | element 5 |
| 8 | -48.638 | 0.2 | air |  |
| 9 | 31.25 | 5 | 1.6204 / 60.3 | element 6 |
| 10 | 109.496 | 3 | air |  |
| 11 | infinity | 59.8 | 1.6825 / 44.5 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 5.7 | 1.575 / 41.3 |  |
| 14 | infinity | 1.044861 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table runs from the eye to the focusing screen. The printed picture size of 6.6 x 8.8 has a
  diagonal of 11 mm, which gives the image height of 5.5.
- Corrected on 2026-12-30: the radius of surface 2 is -17.376; LensAtlas had -17.3762 before,
  because the 2 belongs to a label of the drawing row, not to the radius. Text of the patent.
- Corrected on 2026-12-30: the radius of surface 7 is 26.548; LensAtlas had 26.54819 before, because
  the 19 belongs to a label of the drawing row, not to the radius. Text of the patent.
