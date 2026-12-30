# Camera lens, 8 elements, 100 mm, f/4.1

- lens: US4660940A/example-2
- source: US4660940A
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.1
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha-Nai from the patent "Small-sized wide-angle
lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4.1, with a
half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2424.571 | 8.017 | 1.51633 / 64.1 | element 1 |
| 2 | -614.107 | 0.354 | air |  |
| 3 | 161.699 | 4.424 | 1.80518 / 25.4 | element 2 |
| 4 | 48.498 | 19.715 | air |  |
| 5 | -281.755 | 3.54 | 1.63854 / 55.4 | element 3 |
| 6 | 66.685 | 11.875 | air |  |
| 7 | 91.711 | 15.928 | 1.72151 / 29.2 | element 4 |
| 8 | -293.883 | 8.849 | air |  |
| 9 | 85.902 | 16.37 | 1.72151 / 29.2 | element 5 |
| 10 | -443.562 | 10.335 | air |  |
| 11 | 44.764 | 13.22 | 1.51633 / 64.1 | element 6 |
| 12 | -98.593 | 5.38 | 1.80518 / 25.4 | element 7 |
| 13 | 40.207 | 8.513 | air |  |
| 14 | 1946.735 | 6.849 | 1.62041 / 60.3 | element 8 |
| 15 | -64.01 | 130.668422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
