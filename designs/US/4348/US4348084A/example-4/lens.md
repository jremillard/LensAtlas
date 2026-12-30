# Telephoto lens, 8 elements, 100 mm, f/2.8

- lens: US4348084A/example-4
- source: US4348084A
- example: Example 4, in text.md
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
| 1 | 42.819 | 6.123 | 1.497 / 81.6 | element 1 |
| 2 | -165.112 | 0.17 | air |  |
| 3 | 35.799 | 5.783 | 1.43387 / 95.1 | element 2 |
| 4 | -163.269 | 0.98 | air |  |
| 5 | -119.601 | 1.7 | 1.72047 / 34.6 | element 3 |
| 6 | 89.689 | 10.915 | air |  |
| 7 | 15.878 | 2.041 | 1.58913 / 61.1 | element 4 |
| 8 | 13.799 | 5.532 | air |  |
| 9 | -71.83 | 2.041 | 1.80518 / 25.4 | element 5 |
| 10 | -24.673 | 0.85 | 1.6134 / 43.8 | element 6 |
| 11 | 28.817 | 11.588 | air |  |
| 12 | 60.563 | 0.85 | 1.6968 / 55.5 | element 7 |
| 13 | 19.768 | 2.721 | 1.618 / 63.4 | element 8 |
| 14 | -90.954 | 38.607814 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.595 | mm | 0.154 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
