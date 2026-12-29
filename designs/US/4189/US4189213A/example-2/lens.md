# Zoom lens, 14 elements, 50 mm, f/4.5

- lens: US4189213A/example-2
- source: US4189213A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 4.5
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 50 mm at f/4.5, with a half field of 24.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 308.3 | 2 | 1.7495 / 35 | element 1 |
| 2 | 111 | 12 | 1.50032 / 81.9 | element 2 |
| 3 | -388.141 | 0.2 | air |  |
| 4 | 106.7 | 8 | 1.52 / 70.1 | element 3 |
| 5 | 2072.54 | 1.107 | air |  |
| 6 | 2900 | 2 | 1.713 / 53.9 | element 4 |
| 7 | 46.959 | 9.2 | air |  |
| 8 | -65.2 | 2 | 1.62041 / 60.3 | element 5 |
| 9 | 39.92 | 7.1 | 1.68893 / 31.1 | element 6 |
| 10 | -511.393 | 104.031 | air |  |
| 11 | 415.9 | 5.1 | 1.52 / 70.1 | element 7 |
| 12 | -83.802 | 0.2 | air |  |
| 13 | 68.5 | 10.2 | 1.52 / 70.1 | element 8 |
| 14 | -48.65 | 2 | 1.80518 / 25.5 | element 9 |
| 15 | -97.436 | 4.459 | air |  |
| 16 | -132 | 2 | 1.6935 / 53.6 | element 10 |
| 17 | 84.224 | 1.542 | air |  |
| 18 | 35.2 | 5.5 | 1.53256 / 46 | element 11 |
| 19 | 401.093 | 1 | air |  |
| 20 | 941.6 | 2 | 1.74443 / 49.4 | element 12 |
| 21 | 135.5 | 57.5 | air |  |
| 22 | -21.47 | 2.5 | 1.76684 / 46.6 | element 13 |
| 23 | -35.094 | 0.2 | air |  |
| 24 | 70 | 5.5 | 1.51783 / 61.1 | element 14 |
| 25 | -137.617 | 39.46482 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.466 | mm | 0.158 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
