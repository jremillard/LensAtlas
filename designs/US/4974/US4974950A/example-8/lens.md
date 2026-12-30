# Telephoto lens, 7 elements, 300 mm, f/5.6

- lens: US4974950A/example-8
- source: US4974950A
- example: Example 8, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 5.6
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaishi from the patent "Optical system for deflecting image". It
has 7 elements with spherical surfaces only. The focal length is 300 mm at f/5.6, with a half field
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
| 1 | 102.861 | 2.9 | 1.72916 / 54.7 | element 1 |
| 2 | 276.1 | -0.1 | air |  |
| 3 | 103.821 | 5.19 | 1.65844 / 50.9 | element 2 |
| 4 | -181.826 | -0.4 | air |  |
| 5 | -192.021 | 3.93 | 1.72047 / 34.7 | element 3 |
| 6 | 128.051 | 72.86 | air |  |
| 7 | -200 | 6.07 | 1.53256 / 45.9 | element 4 |
| 8 | -114.64 | 8.36 | air |  |
| 9 | -291.075 | 5.05 | 1.755 / 52.3 | element 5 |
| 10 | 85.495 | 15.92 | air |  |
| 11 | -30.811 | 2.09 | 1.58267 / 46.4 | element 6 |
| 12 | -35.666 | -0 | air |  |
| 13 | 133.88 | 2.97 | 1.757 / 47.8 | element 7 |
| 14 | -469.32 | 136.21237 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
