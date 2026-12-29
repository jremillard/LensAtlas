# Zoom lens, 12 elements, 38.8 mm, f/4.2

- lens: US5666229A/embodiment-22
- source: US5666229A
- example: Embodiment 22, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.8
- f_number: 4.2
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements with spherical surfaces only. The focal length is 38.8 mm at f/4.2, with a half field of
29.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100.5729 | 1.5 | 1.80384 / 33.89 | element 1 |
| 2 | 42.6868 | 3.51 | 1.56384 / 60.69 | element 2 |
| 3 | -71.3582 | 0.13 | air |  |
| 4 | 39.2139 | 3.01 | 1.6228 / 57.03 | element 3 |
| 5 | -183.95 | 2.1349 | air |  |
| 6 | -31.2574 | 1.26 | 1.80411 / 46.54 | element 4 |
| 7 | 26.1122 | 1 | air |  |
| 8 | 18.5106 | 2.76 | 1.78472 / 25.8 | element 5 |
| 9 | -85.1359 | 1 | air |  |
| 10 | -21.4109 | 1.26 | 1.76684 / 46.8 | element 6 |
| 11 | 301.5949 | 3.5163 | air |  |
| 12 | -2139.4562 | 1.88 | 1.5186 / 69.98 | element 7 |
| 13 | -17.717 | 4.0186 | air |  |
| 14 | 23.2348 | 3.27 | 1.53996 / 59.6 | element 8 |
| 15 | -12.1777 | 1.26 | 1.80518 / 25.35 | element 9 |
| 16 | -32.5065 | 0.63 | air |  |
| 17 | infinity | 14.2797 | air | stop |
| 18 | -64.1787 | 2.89 | 1.80518 / 25.35 | element 10 |
| 19 | -18.9047 | 0.68 | air |  |
| 20 | -25.1436 | 1.26 | 1.84042 / 45.35 | element 11 |
| 21 | -120.8813 | 4.1 | air |  |
| 22 | -12.9063 | 1.51 | 1.77279 / 49.45 | element 12 |
| 23 | -53.5807 | 9.471214 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8 | mm | 0.155 | printed | lens table of Embodiment 22 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.4962 | mm | 0.038 | printed | lens table of Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 13, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
