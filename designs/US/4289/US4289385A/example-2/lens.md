# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4289385A/example-2
- source: US4289385A
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographic lens with rear
stop diaphragm". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.8, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.779 | 10.912 | 1.62299 / 58.1 | element 1 |
| 2 | 185.699 | 1.21 | air |  |
| 3 | 33.431 | 15.832 | 1.51633 / 64.1 | element 2 |
| 4 | 78.549 | 3.075 | air |  |
| 5 | 2285.548 | 3.591 | 1.80518 / 25.4 | element 3 |
| 6 | 22.818 | 10.218 | air |  |
| 7 | -33.669 | 3.353 | 1.71736 / 29.5 | element 4 |
| 8 | -29.566 | 2.301 | air |  |
| 9 | 41.904 | 3.254 | 1.66446 / 35.8 | element 5 |
| 10 | 179.908 | 51.229802 | air | to the image |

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
- Stop: the text says that it is behind the last lens. Its distance is not printed.
