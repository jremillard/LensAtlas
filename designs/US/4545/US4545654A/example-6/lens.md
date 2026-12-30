# Telephoto lens, 8 elements, 100 mm, f/5.71

- lens: US4545654A/example-6
- source: US4545654A
- example: Example 6, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.71
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright telephoto lens". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/5.71, with a half field
of 4.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.521 | 1.553 | 1.48749 / 70.1 | element 1 |
| 2 | -128.015 | 0.383 | air |  |
| 3 | 26.444 | 2.561 | 1.497 / 81.6 | element 2 |
| 4 | -73.748 | 0.414 | air |  |
| 5 | -59.018 | 1.363 | 1.7432 / 49.3 | element 3 |
| 6 | 30.898 | 0.334 | air |  |
| 7 | 27.564 | 2.31 | 1.497 / 81.6 | element 4 |
| 8 | -70.358 | 6.045 | air |  |
| 9 | -35.301 | 0.839 | 1.762 / 40.1 | element 5 |
| 10 | 63.568 | 4.628 | air |  |
| 11 | -106.265 | 1.234 | 1.72151 / 29.2 | element 6 |
| 12 | -24.41 | 12.258 | air |  |
| 13 | 28.885 | 1.18 | 1.6935 / 53.2 | element 7 |
| 14 | 165.409 | 2.205 | air |  |
| 15 | -59.655 | 0.676 | 1.56883 / 56.3 | element 8 |
| 16 | 17.731 | 41.367874 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.37 | mm | 0.165 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The back focus is the printed overall length 79.353 less the sum of the thicknesses, 37.983.
