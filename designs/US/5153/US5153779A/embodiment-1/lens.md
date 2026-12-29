# Reproduction lens, 5 elements, 21.4 mm, f/3.5

- lens: US5153779A/embodiment-1
- source: US5153779A
- example: Embodiment 1, in text.md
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

- Object at a distance of 250.4686 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.059 | 2.234 | 1.48749 / 70.21 | element 1 |
| 2 | 8.216 | 6.199 | air |  |
| 3 | 14.872 | 10 | 1.783 / 36.15 | element 2 |
| 4 | -15.203 | 0.05 | air |  |
| 5 | -14.966 | 1.751 | 1.84666 / 23.89 | element 3 |
| 6 | 17.2 | 1.256 | air |  |
| 7 | -58.786 | 3.317 | 1.755 / 52.33 | element 4 |
| 8 | -11.878 | 0.05 | air |  |
| 9 | 15.37 | 5.996 | 1.755 / 52.33 | element 5 |
| 10 | 15.731 | 16.794 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.155382 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.4 | mm | 0.0856 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification 0.088 without a sign and no object distance. The object
  distance and the last thickness are calculated from it.
