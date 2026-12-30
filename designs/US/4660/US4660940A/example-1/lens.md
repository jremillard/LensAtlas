# Camera lens, 8 elements, 100 mm, f/4.1

- lens: US4660940A/example-1
- source: US4660940A
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.1
- half_field_deg: 38.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha-Nai from the patent "Small-sized wide-angle
lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4.1, with a
half field of 38.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5781.808 | 7.92 | 1.51633 / 64.1 | element 1 |
| 2 | -544.629 | 0.354 | air |  |
| 3 | 161.965 | 4.425 | 1.7495 / 35.3 | element 2 |
| 4 | 46.863 | 22.675 | air |  |
| 5 | -128.013 | 3.54 | 1.51633 / 64.1 | element 3 |
| 6 | 71.544 | 10.776 | air |  |
| 7 | 478.029 | 12.394 | 1.7495 / 35.3 | element 4 |
| 8 | -186.159 | 0.531 | air |  |
| 9 | 71.24 | 20.473 | 1.6779 / 55.3 | element 5 |
| 10 | -198.374 | 34.557 | air |  |
| 11 | 144.315 | 16.298 | 1.6968 / 55.5 | element 6 |
| 12 | -33.911 | 3.614 | 1.834 / 37.2 | element 7 |
| 13 | 86.158 | 4.571 | air |  |
| 14 | 1392.204 | 5.931 | 1.6968 / 55.5 | element 8 |
| 15 | -67.681 | 131.508786 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
