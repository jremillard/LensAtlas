# Telephoto lens, 8 elements, 100 mm, f/4.5

- lens: US4904070A/example-5
- source: US4904070A
- example: Example 5, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field
of 3.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.513 | 3.6 | 1.497 / 81.6 | element 1 |
| 2 | -53.637 | 1.43 | air |  |
| 3 | -48.905 | 1.03 | 1.7859 / 44.2 | element 2 |
| 4 | 289.532 | 0.26 | air |  |
| 5 | 28.878 | 2.88 | 1.497 / 81.6 | element 3 |
| 6 | 328.636 | 17.52 | air |  |
| 7 | 19.938 | 0.9 | 1.6935 / 53.2 | element 4 |
| 8 | 9.779 | 3 | 1.48749 / 70.2 | element 5 |
| 9 | 60.73 | 5.84 | air |  |
| 10 | 33.01 | 1.28 | 1.76182 / 26.5 | element 6 |
| 11 | 565.744 | 0.54 | air |  |
| 12 | -1371.341 | 0.64 | 1.6968 / 55.5 | element 7 |
| 13 | 11.602 | 17.5 | air |  |
| 14 | -11.96 | 1.28 | 1.56444 / 43.8 | element 8 |
| 15 | -10.927 | 19.206982 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 19.23 | mm | 0.0769 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
