# Projection lens, 6 elements, 100 mm, f/7

- lens: US4913540A/example-4
- source: US4913540A
- example: Example 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 7
- half_field_deg: 26
- magnification: -0.057
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telecentric projection
lens system". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/7,
with a half field of 26 degrees. It is used at a magnification of -0.057.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1758.77 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.887 | 2.5 | 1.834 / 37.2 | element 1 |
| 2 | -9326.456 | 23.61 | air |  |
| 3 | 245.32 | 2.5 | 1.7725 / 49.6 | element 2 |
| 4 | 68.936 | 12.78 | air |  |
| 5 | -29.692 | 3.12 | 1.80518 / 25.4 | element 3 |
| 6 | 441.727 | 22.26 | 1.6485 / 53 | element 4 |
| 7 | -44.874 | 0.62 | air |  |
| 8 | -315.904 | 15.15 | 1.65844 / 50.9 | element 5 |
| 9 | -82.74 | 0.62 | air |  |
| 10 | 204.165 | 20.25 | 1.65844 / 50.9 | element 6 |
| 11 | -185.436 | 97.28842 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.057 but no object distance. The object distance and the
  last thickness are calculated from it.
