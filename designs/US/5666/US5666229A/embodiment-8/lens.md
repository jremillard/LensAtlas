# Zoom lens, 10 elements, 38.8 mm, f/3.8

- lens: US5666229A/embodiment-8
- source: US5666229A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.8
- f_number: 3.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.8 mm at f/3.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.7432 | 1.625 | 1.80518 / 25.35 | element 1 |
| 2 | 25.6136 | 0.625 | air |  |
| 3 | 22.6914 | 3.5 | 1.5168 / 64.1 | element 2 |
| 4 | -308.3111 | 2.7116 | air |  |
| 5 | -22.3682 | 1.25 | 1.77279 / 49.45 | element 3 |
| 6 | 25.0826 | 2.875 | 1.71736 / 29.46 | element 4 |
| 7 | -262.0955 | 5.3867 | air |  |
| 8 | -118.965 | 2 | 1.6935 / 53.72 | element 5 |
| 9 | -28.331 | 3.9091 | air |  |
| 10 | infinity | 1.875 | air | stop |
| 11 | 29.9815 | 3.75 | 1.5186 / 69.98 | element 6 |
| 12 | -12.5527 | 1.5 | 1.80384 / 33.89 | element 7 |
| 13 | -21.7448 | 12.9295 | air |  |
| 14 | -33.496 | 2.75 | 1.7552 / 27.61 | element 8 |
| 15 | -21.3897 | 1.875 | air |  |
| 16 | -68.8834 | 1.5 | 1.7481 / 52.3 | element 9 |
| 17 | -369.8287 | 4.125 | air |  |
| 18 | -15.2111 | 1.5 | 1.713 / 53.93 | element 10 |
| 19 | -392.9243 | 9.608493 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8 | mm | 0.155 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.6082 | mm | 0.0384 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 7, 9, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
