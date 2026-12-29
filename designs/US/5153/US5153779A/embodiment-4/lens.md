# Reproduction lens, 5 elements, 21.4 mm, f/3.5

- lens: US5153779A/embodiment-4
- source: US5153779A
- example: Embodiment 4, in text.md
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

- Object at a distance of 249.2282 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.192 | 0.8 | 1.497 / 81.61 | element 1 |
| 2 | 9.953 | 13.137 | air |  |
| 3 | 11.842 | 7.426 | 1.695 / 42.16 | element 2 |
| 4 | -177.798 | 0.294 | air |  |
| 5 | -20.457 | 0.964 | 1.75084 / 27.69 | element 3 |
| 6 | 13.895 | 1.193 | air |  |
| 7 | -115.918 | 1.242 | 1.651 / 56.15 | element 4 |
| 8 | -10.861 | 0.05 | air |  |
| 9 | 15.559 | 8.834 | 1.651 / 56.15 | element 5 |
| 10 | 20.751 | 15.548 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.20017 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.4 | mm | 0.0856 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification 0.088 without a sign and no object distance. The object
  distance and the last thickness are calculated from it.
