# Zoom lens, 10 elements, 38.8 mm, f/3.9

- lens: US5666229A/embodiment-19
- source: US5666229A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.8
- f_number: 3.9
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.8 mm at f/3.9, with a half field of
29.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.8434 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -39.8476 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -67.6229 | 2.6847 | air |  |
| 4 | -21.7663 | 1.256 | 1.79668 / 45.37 | element 3 |
| 5 | 31.6545 | 2.763 | 1.86074 / 23.01 | element 4 |
| 6 | -203.4848 | 5.9634 | air |  |
| 7 | -84.5769 | 1.758 | 1.58913 / 61.09 | element 5 |
| 8 | -26.0816 | 1.2558 | air |  |
| 9 | infinity | 1.884 | air | stop |
| 10 | 34.9165 | 3.265 | 1.5186 / 69.98 | element 6 |
| 11 | -12.1485 | 1.507 | 1.80518 / 25.35 | element 7 |
| 12 | -20.8015 | 14.0707 | air |  |
| 13 | -79.6581 | 2.888 | 1.80518 / 25.35 | element 8 |
| 14 | -24.1267 | 0.628 | air |  |
| 15 | -65.6891 | 1.381 | 1.84042 / 43.35 | element 9 |
| 16 | 653.3201 | 4.772 | air |  |
| 17 | -14.8026 | 1.507 | 1.77279 / 49.45 | element 10 |
| 18 | -567.1514 | 9.505905 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8 | mm | 0.155 | printed | lens table of Embodiment 19 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.5049 | mm | 0.038 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 6, 8, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
