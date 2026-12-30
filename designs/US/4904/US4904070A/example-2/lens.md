# Telephoto lens, 8 elements, 100 mm, f/4.5

- lens: US4904070A/example-2
- source: US4904070A
- example: Example 2, in text.md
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
| 1 | 46.089 | 3.33 | 1.497 / 81.6 | element 1 |
| 2 | -64.992 | 1.17 | air |  |
| 3 | -47.961 | 1.03 | 1.7432 / 49.3 | element 2 |
| 4 | -1499.173 | 0.26 | air |  |
| 5 | 21.802 | 3.56 | 1.497 / 81.6 | element 3 |
| 6 | 174.386 | 8.85 | air |  |
| 7 | 29.561 | 0.9 | 1.72 / 50.2 | element 4 |
| 8 | 10.012 | 3.85 | 1.48749 / 70.2 | element 5 |
| 9 | 126.695 | 6.9 | air |  |
| 10 | 46.586 | 0.99 | 1.78472 / 25.7 | element 6 |
| 11 | 204.972 | 0.77 | 1.60311 / 60.7 | element 7 |
| 12 | 12.672 | 21.45 | air |  |
| 13 | -12.361 | 1.28 | 1.76182 / 26.5 | element 8 |
| 14 | -11.867 | 22.515091 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 22.6 | mm | 0.0904 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
