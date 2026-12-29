# Telephoto lens, 9 elements, 100 mm, f/4.5

- lens: US4812026A/example-2
- source: US4812026A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field
of 4.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.539 | 5.01 | 1.497 / 81.6 | element 1 |
| 2 | 666.381 | 0.34 | air |  |
| 3 | 22.968 | 2.73 | 1.497 / 81.6 | element 2 |
| 4 | 43.289 | 4.4 | air |  |
| 5 | -90.062 | 1.02 | 1.79952 / 42.2 | element 3 |
| 6 | 13.29 | 0.22 | air |  |
| 7 | 11.858 | 3.69 | 1.497 / 81.6 | element 4 |
| 8 | -259.715 | 5.95 | air |  |
| 9 | 17.351 | 3.44 | 1.58144 / 40.7 | element 5 |
| 10 | -10.097 | 0.96 | 1.7725 / 49.6 | element 6 |
| 11 | 52.531 | 1.76 | air |  |
| 12 | -5892.525 | 1.53 | 1.834 / 37.2 | element 7 |
| 13 | -12.608 | 0.66 | 1.7725 / 49.6 | element 8 |
| 14 | 14.221 | 14.37 | air |  |
| 15 | 20.986 | 1.56 | 1.56138 / 45.2 | element 9 |
| 16 | 40.693 | 20.353171 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.34 | mm | 0.0814 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
