# Telephoto lens, 8 elements, 100 mm, f/2.8

- lens: US4348084A/example-1
- source: US4348084A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Tele-photographic lens of large aperture
ratio". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 4.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.022 | 5.613 | 1.497 / 81.6 | element 1 |
| 2 | -198.074 | 0.17 | air |  |
| 3 | 35.074 | 5.783 | 1.497 / 81.6 | element 2 |
| 4 | -214.081 | 1.051 | air |  |
| 5 | -147.297 | 1.7 | 1.6727 / 32.1 | element 3 |
| 6 | 69.04 | 10.307 | air |  |
| 7 | 15.878 | 2.041 | 1.58913 / 61.1 | element 4 |
| 8 | 13.769 | 5.517 | air |  |
| 9 | -85.014 | 2.041 | 1.7552 / 27.5 | element 5 |
| 10 | -23.328 | 0.85 | 1.62374 / 47.1 | element 6 |
| 11 | 28.488 | 12.09 | air |  |
| 12 | 58.66 | 0.85 | 1.58904 / 53.3 | element 7 |
| 13 | 17.971 | 2.721 | 1.54771 / 62.9 | element 8 |
| 14 | -81.504 | 39.256654 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.24 | mm | 0.157 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
