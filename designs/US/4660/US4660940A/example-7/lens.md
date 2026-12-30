# Camera lens, 9 elements, 100 mm, f/3.6

- lens: US4660940A/example-7
- source: US4660940A
- example: Example 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 44.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha-Nai from the patent "Small-sized wide-angle
lens". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/3.6, with a
half field of 44.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 562.493 | 13.055 | 1.51633 / 64.1 | element 1 |
| 2 | 4109.489 | 0.556 | air |  |
| 3 | 117.132 | 6.944 | 1.834 / 37.2 | element 2 |
| 4 | 59.721 | 12.639 | air |  |
| 5 | 105.499 | 6.111 | 1.6968 / 55.5 | element 3 |
| 6 | 51.399 | 14.389 | air |  |
| 7 | 181.228 | 5.555 | 1.6968 / 55.5 | element 4 |
| 8 | 59.444 | 12.278 | air |  |
| 9 | 158.331 | 32.777 | 1.68893 / 31.1 | element 5 |
| 10 | -315.879 | 0.833 | air |  |
| 11 | 136.493 | 43 | 1.51633 / 64.1 | element 6 |
| 12 | -77.146 | 30.417 | air |  |
| 13 | 1333.316 | 15.278 | 1.713 / 53.8 | element 7 |
| 14 | -42.833 | 4.167 | 1.834 / 37.2 | element 8 |
| 15 | 129.104 | 2.361 | air |  |
| 16 | 1291.239 | 9.5 | 1.713 / 53.8 | element 9 |
| 17 | -78.777 | 167.923369 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
