# Camera lens, 9 elements, 1 mm, f/3.5

- lens: US4190323A/example-2
- source: US4190323A
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens with high
zoom ratio". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with
a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.9262 | 0.1021 | 1.618 / 63.4 | element 1 |
| 2 | -9.4751 | 0.0035 | air |  |
| 3 | 3.9261 | 0.0417 | 1.83481 / 42.7 | element 2 |
| 4 | 0.8307 | 0.299 | air |  |
| 5 | -14.8346 | 0.0486 | 1.6968 / 55.5 | element 3 |
| 6 | 2.4413 | 0.1038 | air |  |
| 7 | 1.4396 | 0.1483 | 1.7618 / 27.1 | element 4 |
| 8 | 6.4718 | 1.7942 | air |  |
| 9 | 2.8732 | 0.0962 | 1.72916 / 54.7 | element 5 |
| 10 | -6.2235 | 0.0035 | air |  |
| 11 | 1.2366 | 0.117 | 1.51633 / 64.1 | element 6 |
| 12 | 8.4407 | 0.0035 | air |  |
| 13 | 0.6543 | 0.117 | 1.51118 / 51 | element 7 |
| 14 | 1.1566 | 0.1014 | air |  |
| 15 | 4.0161 | 0.1816 | 1.84666 / 23.9 | element 8 |
| 16 | 0.6109 | 0.15 | air |  |
| 17 | 5.9169 | 0.0917 | 1.60342 / 38 | element 9 |
| 18 | -1.4876 | 1.524538 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
