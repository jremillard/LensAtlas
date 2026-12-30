# Telephoto lens, 12 elements, 300 mm, f/2.8

- lens: US4907868A/example-2
- source: US4907868A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2.8
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system for deflecting image". It
has 12 elements with spherical surfaces only. The focal length is 300 mm at f/2.8, with a half field
of 4.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.125 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.55 | 18.85 | 1.43387 / 95.1 | element 1 |
| 2 | -471.95 | 1.22 | air |  |
| 3 | 104.11 | 16.3 | 1.497 / 81.6 | element 2 |
| 4 | -623.4 | 4.21 | air |  |
| 5 | -339.19 | 5.6 | 1.72047 / 34.7 | element 3 |
| 6 | 257.2 | 15.28 | air |  |
| 7 | 52.16 | 6.11 | 1.58913 / 61 | element 4 |
| 8 | 43.31 | 31.15 | air |  |
| 9 | -185.15 | 6.11 | 1.80518 / 25.4 | element 5 |
| 10 | -61.14 | 2.55 | 1.6134 / 43.8 | element 6 |
| 11 | 86.48 | 28.21 | air |  |
| 12 | 573.71 | 6.42 | 1.5927 / 35.3 | element 7 |
| 13 | -53.11 | 2.55 | 1.7725 / 49.6 | element 8 |
| 14 | 270.99 | 11.67 | air |  |
| 15 | 48.54 | 6.62 | 1.618 / 63.4 | element 9 |
| 16 | 646.86 | 10.22 | air |  |
| 17 | -155.78 | 2.55 | 1.72047 / 34.7 | element 10 |
| 18 | 54.73 | 19.21 | air |  |
| 19 | 251.7 | 5.6 | 1.60311 / 60.7 | element 11 |
| 20 | -117.86 | 4.95 | air |  |
| 21 | 110.83 | 5.6 | 1.618 / 63.4 | element 12 |
| 22 | -785.11 | 89.731786 | air | to the image |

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
