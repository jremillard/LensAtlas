# Telephoto lens, 13 elements, 300 mm, f/4.6

- lens: US5121978A/example-2
- source: US5121978A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 4.6
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image blur compensating
telephotographic lens". It has 13 elements with spherical surfaces only. The focal length is 300 mm
at f/4.6, with a half field of 4.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.817 | 9.52 | 1.497 / 81.6 | element 1 |
| 2 | -243.416 | 0.3 | air |  |
| 3 | 52.898 | 13.06 | 1.43387 / 95.2 | element 2 |
| 4 | 666.583 | 1.18 | air |  |
| 5 | -2219.802 | 3.7 | 1.834 / 37.2 | element 3 |
| 6 | 161.966 | 28.07 | air |  |
| 7 | 169.331 | 7.21 | 1.80518 / 25.4 | element 4 |
| 8 | -54.247 | 2.8 | 1.72047 / 34.7 | element 5 |
| 9 | 42.934 | 5.73 | air |  |
| 10 | -99.513 | 2.2 | 1.7725 / 49.6 | element 6 |
| 11 | 49.976 | 4.17 | 1.7552 / 27.5 | element 7 |
| 12 | 156.119 | 4 | air |  |
| 13 | 85.095 | 6 | 1.51633 / 64.1 | element 8 |
| 14 | -67.519 | 0.1 | air |  |
| 15 | 66.155 | 7.84 | 1.54869 / 45.6 | element 9 |
| 16 | -45.986 | 2.2 | 1.80518 / 25.4 | element 10 |
| 17 | -786.383 | 8.04 | air |  |
| 18 | -202.454 | 2.96 | 1.48749 / 70.2 | element 11 |
| 19 | -89.236 | 16.01 | air |  |
| 20 | -87.569 | 2.1 | 1.804 / 46.6 | element 12 |
| 21 | 64.485 | 15.23 | air |  |
| 22 | 81.82 | 3.7 | 1.80518 / 25.4 | element 13 |
| 23 | 2118.245 | 84.839473 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
