# Zoom lens, 10 elements, 38.8 mm, f/4.3

- lens: US5666229A/embodiment-10
- source: US5666229A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.8
- f_number: 4.3
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.8 mm at f/4.3, with a half field of
28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.6786 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -42.1558 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -73.5641 | 2.1349 | air |  |
| 4 | -22.9014 | 1.256 | 1.79668 / 45.37 | element 3 |
| 5 | 16.3256 | 0.879 | air |  |
| 6 | 17.068 | 2.134 | 1.80518 / 25.35 | element 4 |
| 7 | 99.5856 | 3.8931 | air |  |
| 8 | -3716.4597 | 1.884 | 1.717 / 48.04 | element 5 |
| 9 | -30.9835 | 2.7628 | air |  |
| 10 | infinity | 1.884 | air | stop |
| 11 | 45.5012 | 3.518 | 1.5186 / 69.98 | element 6 |
| 12 | -10.4209 | 1.507 | 1.80518 / 25.35 | element 7 |
| 13 | -18.0293 | 15.6901 | air |  |
| 14 | -73.3316 | 3.14 | 1.80518 / 35.35 | element 8 |
| 15 | -26.0305 | 2.13 | air |  |
| 16 | -34.1206 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | -76.7867 | 3.316 | air |  |
| 18 | -17.1995 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -4504.6071 | 9.768808 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8 | mm | 0.155 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.7703 | mm | 0.0391 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 7, 9, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
