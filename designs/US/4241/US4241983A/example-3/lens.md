# Telephoto lens, 6 elements, 100 mm, f/4.5

- lens: US4241983A/example-3
- source: US4241983A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto lens". It has 6 elements with
spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of 2.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.48 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.863 | 3.75 | 1.43387 / 95.1 | element 1 |
| 2 | -33.67 | 1.87 | air |  |
| 3 | -29.852 | 1.1 | 1.7859 / 44.2 | element 2 |
| 4 | -292.016 | 0.83 | air |  |
| 5 | 31.613 | 2.49 | 1.497 / 81.6 | element 3 |
| 6 | -89.181 | 11.61 | air |  |
| 7 | 11.71 | 1 | 1.58913 / 61.1 | element 4 |
| 8 | 10.081 | 2.91 | air |  |
| 9 | 61.753 | 1.1 | 1.7552 / 27.5 | element 5 |
| 10 | -99.094 | 0.6 | 1.713 / 53.9 | element 6 |
| 11 | 23.246 | 51.850036 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints a total length of 79.46 from surface 1 to the image plane. The table gives 79.11
  to the paraxial focus. The same small difference is in all examples of the patent.
