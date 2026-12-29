# Camera lens, 10 elements, 30.8 mm, f/4.1

- lens: US5144489A/embodiment-18
- source: US5144489A
- example: Embodiment 18, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.8
- f_number: 4.1
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 30.8 mm at f/4.1, with a half field of
34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.856 | 3 | 1.5186 / 69.9 | element 1 |
| 2 | 56.752 | 2.1 | air |  |
| 3 | -21.71 | 1.6 | 1.78797 / 47.5 | element 2 |
| 4 | 131.049 | 2 | air |  |
| 5 | -57.967 | 1.1 | 1.77279 / 49.4 | element 3 |
| 6 | 9.708 | 4.1 | 1.717 / 48.1 | element 4 |
| 7 | -28.234 | 0.2 | air |  |
| 8 | 23.603 | 4 | 1.54739 / 53.5 | element 5 |
| 9 | -10.646 | 1.1 | 1.79504 / 28.6 | element 6 |
| 10 | -17.746 | 1.86 | air |  |
| 11 | -99.987 | 1.1 | 1.61272 / 58.5 | element 7 |
| 12 | -46.043 | 11.8781 | air |  |
| 13 | -67.661 | 3.3 | 1.7495 / 35.2 | element 8 |
| 14 | -16.203 | 0.8 | air |  |
| 15 | -17.198 | 1.2 | 1.86994 / 39.8 | element 9 |
| 16 | -386.612 | 6.1 | air |  |
| 17 | -11.367 | 1.2 | 1.62041 / 60.1 | element 10 |
| 18 | -27.021 | 3.792872 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.8 | mm | 0.123 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 12 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
