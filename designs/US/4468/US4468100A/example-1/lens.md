# Camera lens, 7 elements, 28.78 mm, f/2.8

- lens: US4468100A/example-1
- source: US4468100A
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.78
- f_number: 2.8
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle photographic lens".
It has 7 elements with spherical surfaces only. The focal length is 28.78 mm at f/2.8, with a half
field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38 | 1.4 | 1.58913 / 61 | element 1 |
| 2 | 16.614 | 6.46 | air |  |
| 3 | 34 | 1.3 | 1.51633 / 64.1 | element 2 |
| 4 | 14.85 | 7.17 | air |  |
| 5 | 25.674 | 4.5 | 1.7 / 48.1 | element 3 |
| 6 | -151.327 | 4.62 | air |  |
| 7 | 94.86 | 4.75 | 1.65844 / 50.9 | element 4 |
| 8 | -28.09 | 4 | air |  |
| 9 | -17.929 | 3.33 | 1.76182 / 26.6 | element 5 |
| 10 | 48.28 | 1.19 | air |  |
| 11 | -33.552 | 2.4 | 1.6935 / 53.2 | element 6 |
| 12 | -16.16 | 0.1 | air |  |
| 13 | -1141.732 | 2.5 | 1.6935 / 53.2 | element 7 |
| 14 | -30.5 | 36.794842 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.78 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.79 | mm | 0.147 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
