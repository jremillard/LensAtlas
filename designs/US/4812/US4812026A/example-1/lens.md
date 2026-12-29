# Telephoto lens, 9 elements, 100 mm, f/4.5

- lens: US4812026A/example-1
- source: US4812026A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field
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
| 1 | 19.701 | 4.11 | 1.497 / 81.6 | element 1 |
| 2 | 138.854 | 0.39 | air |  |
| 3 | 23.813 | 2.63 | 1.497 / 81.6 | element 2 |
| 4 | 51.454 | 8.06 | air |  |
| 5 | -77.251 | 1.09 | 1.834 / 37.2 | element 3 |
| 6 | 12.833 | 0.18 | air |  |
| 7 | 11.341 | 3.62 | 1.497 / 81.6 | element 4 |
| 8 | -82.282 | 4.46 | air |  |
| 9 | 14.271 | 3.17 | 1.62004 / 36.3 | element 5 |
| 10 | -10.191 | 0.86 | 1.7859 / 44.2 | element 6 |
| 11 | 35.286 | 1.38 | air |  |
| 12 | -236.315 | 1.55 | 1.834 / 37.2 | element 7 |
| 13 | -10.636 | 0.69 | 1.7725 / 49.6 | element 8 |
| 14 | 13.382 | 13.79 | air |  |
| 15 | 21.701 | 1.55 | 1.56444 / 43.8 | element 9 |
| 16 | 58.77 | 20.759582 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.75 | mm | 0.083 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
