# Zoom lens, 13 elements, 38.79 mm, f/4.1

- lens: US5666229A/embodiment-31
- source: US5666229A
- example: Embodiment 31, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.79
- f_number: 4.1
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements with spherical surfaces only. The focal length is 38.79 mm at f/4.1, with a half field of
31.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.6549 | 1.38 | 1.86074 / 23.01 | element 1 |
| 2 | 39.2015 | 4.4 | 1.5186 / 69.98 | element 2 |
| 3 | -62.7175 | 2.2273 | air |  |
| 4 | -45.903 | 1.26 | 1.713 / 53.93 | element 3 |
| 5 | 19.5941 | 3.27 | 1.80458 / 25.5 | element 4 |
| 6 | 178.9901 | 1.51 | air |  |
| 7 | -22.5805 | 1.26 | 1.79668 / 45.37 | element 5 |
| 8 | -73.6686 | 10.8513 | air |  |
| 9 | 79.3709 | 1.88 | 1.58913 / 61.09 | element 6 |
| 10 | -67.2061 | 0.13 | air |  |
| 11 | 20.4984 | 2.51 | 1.58913 / 61.09 | element 7 |
| 12 | -49.3638 | 1.26 | 1.80384 / 33.89 | element 8 |
| 13 | -153.4973 | 3.7674 | air |  |
| 14 | infinity | 1.88 | air | stop |
| 15 | 34.0595 | 2.51 | 1.51835 / 60.23 | element 9 |
| 16 | -18.5751 | 1.26 | 1.80518 / 25.35 | element 10 |
| 17 | -76.0016 | 7.5349 | air |  |
| 18 | -67.5899 | 2.89 | 1.80518 / 25.35 | element 11 |
| 19 | -16.301 | 1.26 | 1.84042 / 45.35 | element 12 |
| 20 | -92.0923 | 4.63 | air |  |
| 21 | -11.0898 | 1.51 | 1.77279 / 49.95 | element 13 |
| 22 | -22.1015 | 15.117444 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.79 | mm | 0.155 | printed | lens table of Embodiment 31 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.1356 | mm | 0.0605 | printed | lens table of Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 8, 13, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
