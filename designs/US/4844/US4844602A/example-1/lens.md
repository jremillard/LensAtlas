# Telephoto lens, 10 elements, 300 mm, f/2.8

- lens: US4844602A/example-1
- source: US4844602A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 10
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
has 10 elements with spherical surfaces only. The focal length is 300 mm at f/2.8, with a half field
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
| 1 | 121.6 | 16.5 | 1.43387 / 95.1 | element 1 |
| 2 | -1826.7 | 1.2 | air |  |
| 3 | 131.22 | 16 | 1.497 / 81.6 | element 2 |
| 4 | -326.54 | 2.21 | air |  |
| 5 | -301.77 | 5.5 | 1.72047 / 34.7 | element 3 |
| 6 | 279.79 | 34.44 | air |  |
| 7 | 47.58 | 6 | 1.58913 / 61 | element 4 |
| 8 | 41.94 | 38.32 | air |  |
| 9 | -150.05 | 6 | 1.80518 / 25.4 | element 5 |
| 10 | -65.03 | 2.5 | 1.6134 / 43.8 | element 6 |
| 11 | -208.82 | 31.01 | air |  |
| 12 | -151.19 | 5.3 | 1.762 / 40.1 | element 7 |
| 13 | -48.99 | 2.5 | 1.62041 / 60.3 | element 8 |
| 14 | 54.48 | 9 | air |  |
| 15 | 63.92 | 7.44 | 1.64328 / 47.9 | element 9 |
| 16 | -52.28 | 2.5 | 1.80518 / 25.4 | element 10 |
| 17 | -217.88 | 89.110372 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
