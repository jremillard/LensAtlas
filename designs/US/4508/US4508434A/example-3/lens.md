# Camera lens, 7 elements, 84.77 mm, f/1.4

- lens: US4508434A/example-3
- source: US4508434A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.77
- f_number: 1.4
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright medium-range telephoto
lens". It has 7 elements with spherical surfaces only. The focal length is 84.77 mm at f/1.4, with a
half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.762 | 10.38 | 1.72916 / 54.7 | element 1 |
| 2 | 571.681 | 0.15 | air |  |
| 3 | 39.7 | 10.15 | 1.6968 / 56.5 | element 2 |
| 4 | 76.266 | 2.93 | air |  |
| 5 | 226.05 | 5.93 | 1.74 / 28.3 | element 3 |
| 6 | 24.898 | 21.42 | air |  |
| 7 | -31.3 | 2.8 | 1.59551 / 39.2 | element 4 |
| 8 | 220 | 7.6 | 1.7725 / 49.6 | element 5 |
| 9 | -39 | 0.15 | air |  |
| 10 | 87.61 | 3.26 | 1.7725 / 49.6 | element 6 |
| 11 | 1188.661 | 1.4 | air |  |
| 12 | 4058.633 | 3 | 1.72916 / 54.7 | element 7 |
| 13 | -374.842 | 39.366163 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.77 | mm | 0.339 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.37 | mm | 0.157 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
