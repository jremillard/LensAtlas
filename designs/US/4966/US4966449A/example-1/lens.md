# Telephoto lens, 9 elements, 300 mm, f/4.5

- lens: US4966449A/example-1
- source: US4966449A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 300 mm at f/4.5, with a half field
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
| 1 | 86.335 | 10.5 | 1.497 / 81.6 | element 1 |
| 2 | -3296.081 | 0.7 | air |  |
| 3 | 63.593 | 8.2 | 1.497 / 81.6 | element 2 |
| 4 | 149.035 | 26.2 | air |  |
| 5 | -3532.739 | 3.1 | 1.834 / 37.2 | element 3 |
| 6 | 44.276 | 1.5 | air |  |
| 7 | 36.532 | 8.4 | 1.497 / 81.6 | element 4 |
| 8 | 2666.57 | 27.1 | air |  |
| 9 | 65.325 | 5.7 | 1.5927 / 35.3 | element 5 |
| 10 | -29.784 | 1.7 | 1.804 / 46.6 | element 6 |
| 11 | 263.183 | 5 | air |  |
| 12 | -154.129 | 2.3 | 1.5927 / 35.3 | element 7 |
| 13 | -67.081 | 1 | air |  |
| 14 | -128.278 | 1.8 | 1.804 / 46.6 | element 8 |
| 15 | 40.136 | 27.9 | air |  |
| 16 | 58.678 | 3.9 | 1.69895 / 30.1 | element 9 |
| 17 | 169.667 | 60.005315 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 60.01 | mm | 0.24 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
