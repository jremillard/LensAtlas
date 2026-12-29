# Reproduction lens, 5 elements, 21.4 mm, f/3.5

- lens: US5153779A/embodiment-5
- source: US5153779A
- example: Embodiment 5, in text.md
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

- Object at a distance of 252.6365 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.389 | 0.8 | 1.54135 / 71.94 | element 1 |
| 2 | 8.814 | 4.562 | air |  |
| 3 | 15.098 | 10 | 1.88827 / 36.09 | element 2 |
| 4 | -33.432 | 0.068 | air |  |
| 5 | -27.939 | 3.208 | 1.923 / 20.9 | element 3 |
| 6 | 18.155 | 0.62 | air |  |
| 7 | -55.598 | 4.899 | 1.70898 / 54.76 | element 4 |
| 8 | -11.528 | 0.05 | air |  |
| 9 | 17.185 | 6.379 | 1.883 / 40.8 | element 5 |
| 10 | 17.63 | 15.982 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.161922 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.4 | mm | 0.0856 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification 0.088 without a sign and no object distance. The object
  distance and the last thickness are calculated from it.
