# Reproduction lens, 5 elements, 21.4 mm, f/3.5

- lens: US5153779A/embodiment-3
- source: US5153779A
- example: Embodiment 3, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.4
- f_number: 3.5
- half_field_deg: 30
- magnification: -0.088
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Co., Ltd. from the patent "Lens for reading original". It has 5
elements with spherical surfaces only. The focal length is 21.4 mm at f/3.5, with a half field of 30
degrees. It is used at a magnification of -0.088.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 248.026 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.664 | 0.8 | 1.497 / 81.61 | element 1 |
| 2 | 11.069 | 14.467 | air |  |
| 3 | 13.282 | 8.244 | 1.744 / 44.79 | element 2 |
| 4 | 612.415 | 0.353 | air |  |
| 5 | -23.645 | 2.248 | 1.7552 / 27.51 | element 3 |
| 6 | 15.202 | 1.067 | air |  |
| 7 | -405.427 | 1.156 | 1.6779 / 55.33 | element 4 |
| 8 | -12.416 | 0.05 | air |  |
| 9 | 15.8 | 8.885 | 1.6779 / 55.33 | element 5 |
| 10 | 21.041 | 15.371 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.178998 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.4 | mm | 0.0856 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification 0.088 without a sign and no object distance. The object
  distance and the last thickness are calculated from it.
