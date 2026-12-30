# Camera lens, 9 elements, 100 mm, f/4.1

- lens: US4660940A/example-5
- source: US4660940A
- example: Example 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.1
- half_field_deg: 44.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha-Nai from the patent "Small-sized wide-angle
lens". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4.1, with a
half field of 44.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 686.459 | 9.352 | 1.51633 / 64.1 | element 1 |
| 2 | -7573.795 | 0.431 | air |  |
| 3 | 101.154 | 5.394 | 1.834 / 37.2 | element 2 |
| 4 | 48.453 | 8.464 | air |  |
| 5 | 70.767 | 4.746 | 1.63854 / 55.4 | element 3 |
| 6 | 38.676 | 17.393 | air |  |
| 7 | -4507.249 | 4.315 | 1.56883 / 56.3 | element 4 |
| 8 | 63.549 | 6.595 | air |  |
| 9 | 120.137 | 17.259 | 1.68893 / 31.1 | element 5 |
| 10 | -243.899 | 0.647 | air |  |
| 11 | 92.382 | 43.504 | 1.51633 / 64.1 | element 6 |
| 12 | -65.531 | 19.57 | air |  |
| 13 | 747.212 | 10.742 | 1.713 / 53.8 | element 7 |
| 14 | -36.074 | 3.236 | 1.834 / 37.2 | element 8 |
| 15 | 109.879 | 2.242 | air |  |
| 16 | -790.431 | 6.362 | 1.713 / 53.8 | element 9 |
| 17 | -67.993 | 159.302907 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
