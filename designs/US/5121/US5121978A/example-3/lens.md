# Telephoto lens, 12 elements, 300.01 mm, f/4.5

- lens: US5121978A/example-3
- source: US5121978A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300.01
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image blur compensating
telephotographic lens". It has 12 elements with spherical surfaces only. The focal length is 300.01
mm at f/4.5, with a half field of 4.1 degrees.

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
| 1 | 110.73 | 9.77 | 1.497 / 81.6 | element 1 |
| 2 | -510.269 | 0.3 | air |  |
| 3 | 57.369 | 12.57 | 1.43387 / 95.2 | element 2 |
| 4 | 1394.565 | 1.18 | air |  |
| 5 | 10136.539 | 3.7 | 1.834 / 37.2 | element 3 |
| 6 | 115.744 | 37.37 | air |  |
| 7 | 168.672 | 5.54 | 1.80518 / 25.4 | element 4 |
| 8 | -89.513 | 2.8 | 1.72 / 50.2 | element 5 |
| 9 | 45.421 | 4.12 | air |  |
| 10 | 2561.735 | 2.2 | 1.7725 / 49.6 | element 6 |
| 11 | 109.647 | 4 | air |  |
| 12 | 88.666 | 6.3 | 1.618 / 63.4 | element 7 |
| 13 | -147.726 | 0.1 | air |  |
| 14 | 46.879 | 8.31 | 1.51454 / 54.7 | element 8 |
| 15 | -103.724 | 2.2 | 1.80518 / 25.4 | element 9 |
| 16 | 202.199 | 7.64 | air |  |
| 17 | -4599.857 | 3.4 | 1.58144 / 40.7 | element 10 |
| 18 | -78.37 | 6.8 | air |  |
| 19 | -71.385 | 2.1 | 1.7725 / 49.6 | element 11 |
| 20 | 55.106 | 24.2 | air |  |
| 21 | 67.323 | 3.5 | 1.6727 / 32.1 | element 12 |
| 22 | 215.688 | 82.855204 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300.01 | mm | 1.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
