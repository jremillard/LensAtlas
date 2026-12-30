# Camera lens, 9 elements, 100 mm, f/4.1

- lens: US4660940A/example-6
- source: US4660940A
- example: Example 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.1
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha-Nai from the patent "Small-sized wide-angle
lens". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4.1, with a
half field of 44.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 603.962 | 9.62 | 1.51633 / 64.1 | element 1 |
| 2 | 6980.549 | 0.431 | air |  |
| 3 | 124.651 | 5.393 | 1.834 / 37.2 | element 2 |
| 4 | 52.228 | 10.828 | air |  |
| 5 | 102.958 | 4.745 | 1.6968 / 55.5 | element 3 |
| 6 | 49.253 | 11.842 | air |  |
| 7 | 221.177 | 4.314 | 1.6968 / 55.5 | element 4 |
| 8 | 62.62 | 8.412 | air |  |
| 9 | 129.42 | 26.315 | 1.68893 / 31.1 | element 5 |
| 10 | -273.215 | 0.647 | air |  |
| 11 | 93.763 | 37.704 | 1.51633 / 64.1 | element 6 |
| 12 | -76.867 | 25.043 | air |  |
| 13 | 232.849 | 15.832 | 1.713 / 53.8 | element 7 |
| 14 | -37.875 | 3.236 | 1.834 / 37.2 | element 8 |
| 15 | 100.301 | 2.804 | air |  |
| 16 | -330.003 | 7.593 | 1.713 / 53.8 | element 9 |
| 17 | -65.832 | 156.7816 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
