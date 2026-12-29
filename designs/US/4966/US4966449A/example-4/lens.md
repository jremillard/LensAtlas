# Telephoto lens, 9 elements, 400 mm, f/5.6

- lens: US4966449A/example-4
- source: US4966449A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 400
- f_number: 5.6
- half_field_deg: 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 400 mm at f/5.6, with a half field
of 3.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.69 | 9.3 | 1.497 / 81.6 | element 1 |
| 2 | -2085.256 | 1 | air |  |
| 3 | 83.842 | 7.9 | 1.497 / 81.6 | element 2 |
| 4 | 232.703 | 32.9 | air |  |
| 5 | infinity | 3.5 | 1.834 / 37.2 | element 3 |
| 6 | 62.772 | 2 | air |  |
| 7 | 48.824 | 7.3 | 1.497 / 81.6 | element 4 |
| 8 | 394.389 | 47.7 | air |  |
| 9 | 99.532 | 5 | 1.5927 / 35.3 | element 5 |
| 10 | -36.257 | 2 | 1.804 / 46.6 | element 6 |
| 11 | 355.566 | 9.4 | air |  |
| 12 | 77.984 | 2.2 | 1.7725 / 49.6 | element 7 |
| 13 | 35.775 | 9.4 | air |  |
| 14 | -164.162 | 2.3 | 1.7725 / 49.6 | element 8 |
| 15 | 183.368 | 5 | air |  |
| 16 | 63.526 | 3.9 | 1.64769 / 33.8 | element 9 |
| 17 | -475.79 | 97.202103 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 400 | mm | 1.6 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 97.2 | mm | 0.389 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
