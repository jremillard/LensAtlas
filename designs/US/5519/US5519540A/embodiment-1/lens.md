# Telephoto lens, 9 elements, 105 mm, f/2.84

- lens: US5519540A/embodiment-1
- source: US5519540A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105
- f_number: 2.84
- half_field_deg: 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Taking lens for underwater camera". It has 9
elements with spherical surfaces only. The focal length is 105 mm at f/2.84, with a half field of
8.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.5168 / 64.1 |  |
| 2 | infinity | 53.481 | air |  |
| 3 | 94.19 | 5 | 1.6935 / 53.8 | element 1 |
| 4 | -519.938 | 1 | air |  |
| 5 | 33.303 | 6.5 | 1.6935 / 53.8 | element 2 |
| 6 | 93.654 | 1.8 | air |  |
| 7 | 284.394 | 1.8 | 1.69895 / 30 | element 3 |
| 8 | 29.466 | 22.1727 | air |  |
| 9 | -33.534 | 1.8 | 1.61293 / 37 | element 4 |
| 10 | -1000 | 7 | 1.79668 / 45.4 | element 5 |
| 11 | -42.558 | 0.2 | air |  |
| 12 | 131.547 | 4.5 | 1.6935 / 53.8 | element 6 |
| 13 | -166.76 | 3.0531 | air |  |
| 14 | -1273.234 | 3.8 | 1.71736 / 29.5 | element 7 |
| 15 | -63.687 | 6.8 | air |  |
| 16 | -48.249 | 2 | 1.79631 / 40.9 | element 8 |
| 17 | 48.851 | 6.8 | air |  |
| 18 | 50.175 | 5 | 1.58144 / 40.7 | element 9 |
| 19 | -605.708 | 42.065401 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.0697 | mm | 0.168 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 8, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
