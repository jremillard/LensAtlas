# Zoom lens, 11 elements, 38.8 mm, f/4

- lens: US5666229A/embodiment-25
- source: US5666229A
- example: Embodiment 25, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.8
- f_number: 4
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 38.8 mm at f/4, with a half field of 28.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.798 | 3.767 | 1.5186 / 69.98 | element 1 |
| 2 | -44.5884 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -78.7295 | 2.1349 | air |  |
| 4 | -54.9069 | 1.256 | 1.713 / 53.93 | element 3 |
| 5 | 24.4992 | 1.005 | air |  |
| 6 | 17.9303 | 2.261 | 1.7552 / 27.61 | element 4 |
| 7 | 96.514 | 1.256 | air |  |
| 8 | -18.9385 | 1.256 | 1.7481 / 52.3 | element 5 |
| 9 | -146.9549 | 3.5163 | air |  |
| 10 | 353.864 | 1.884 | 1.62041 / 60.14 | element 6 |
| 11 | -21.7044 | 2.7628 | air |  |
| 12 | infinity | 1.884 | air | stop |
| 13 | 24.8823 | 3.265 | 1.53996 / 59.6 | element 7 |
| 14 | -12.7472 | 1.256 | 1.80518 / 25.35 | element 8 |
| 15 | -30.4725 | 13.3197 | air |  |
| 16 | -40.9609 | 3.14 | 1.80518 / 25.35 | element 9 |
| 17 | -18.6 | 1.407 | air |  |
| 18 | -24.1455 | 1.256 | 1.84042 / 43.35 | element 10 |
| 19 | -45.4651 | 3.365 | air |  |
| 20 | -13.2802 | 1.507 | 1.77279 / 49.45 | element 11 |
| 21 | -78.332 | 9.382414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8 | mm | 0.155 | printed | lens table of Embodiment 25 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.386 | mm | 0.0375 | printed | lens table of Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 11, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
