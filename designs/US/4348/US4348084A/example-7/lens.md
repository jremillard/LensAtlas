# Telephoto lens, 8 elements, 100 mm, f/2.8

- lens: US4348084A/example-7
- source: US4348084A
- example: Example 7, in text.md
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
| 1 | 44.71 | 5.79 | 1.43387 / 95.1 | element 1 |
| 2 | -157.835 | 0.24 | air |  |
| 3 | 37.266 | 5.77 | 1.497 / 81.6 | element 2 |
| 4 | -156.6 | 1.17 | air |  |
| 5 | -116.909 | 1.89 | 1.72047 / 34.7 | element 3 |
| 6 | 89.317 | 9.89 | air |  |
| 7 | 16.001 | 2.08 | 1.58913 / 61 | element 4 |
| 8 | 14.231 | 6.53 | air |  |
| 9 | -73.909 | 1.74 | 1.80518 / 25.4 | element 5 |
| 10 | -25.1 | 0.85 | 1.6134 / 43.8 | element 6 |
| 11 | 29.334 | 7.03 | air |  |
| 12 | 99.29 | 0.85 | 1.64 / 60.1 | element 7 |
| 13 | 15.689 | 2.98 | 1.618 / 63.4 | element 8 |
| 14 | -69.68 | 42.933416 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.96 | mm | 0.172 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
