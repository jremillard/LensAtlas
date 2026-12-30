# Camera lens, 9 elements, 100 mm, f/4.1

- lens: US4660940A/example-4
- source: US4660940A
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.1
- half_field_deg: 44.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha-Nai from the patent "Small-sized wide-angle
lens". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4.1, with a
half field of 44.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 692.817 | 9.686 | 1.51633 / 64.1 | element 1 |
| 2 | -9937.903 | 0.432 | air |  |
| 3 | 109.381 | 5.394 | 1.834 / 37.2 | element 2 |
| 4 | 48.797 | 13.61 | air |  |
| 5 | 95.592 | 4.315 | 1.51823 / 59 | element 3 |
| 6 | 45.047 | 16.851 | air |  |
| 7 | -1945.009 | 4.315 | 1.51633 / 64.1 | element 4 |
| 8 | 72.837 | 8.095 | air |  |
| 9 | 172.095 | 17.261 | 1.68893 / 31.1 | element 5 |
| 10 | -231.701 | 0.647 | air |  |
| 11 | 86.612 | 46.717 | 1.51633 / 64.1 | element 6 |
| 12 | -76.792 | 20.014 | air |  |
| 13 | 885.867 | 15.559 | 1.6968 / 55.5 | element 7 |
| 14 | -38.309 | 3.236 | 1.834 / 37.2 | element 8 |
| 15 | 114.318 | 2.035 | air |  |
| 16 | -3540.812 | 6.551 | 1.6968 / 55.5 | element 9 |
| 17 | -68.71 | 159.658818 | air | to the image |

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
