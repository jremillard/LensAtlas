# Camera lens, 7 elements, 100 mm, f/2.1

- lens: US5054899A/example-2
- source: US5054899A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.1
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Medium telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/2.1, with a half field of
12.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.137 | 10.606 | 1.48749 / 70.2 | element 1 |
| 2 | -2824.967 | 0.202 | air |  |
| 3 | 41.45 | 6.465 | 1.618 / 63.4 | element 2 |
| 4 | 73.478 | 8.208 | air |  |
| 5 | -160.506 | 2.02 | 1.6668 / 33 | element 3 |
| 6 | 28.446 | 19.042 | air |  |
| 7 | 50.901 | 6.667 | 1.8061 / 40.9 | element 4 |
| 8 | -59.819 | 3.556 | air |  |
| 9 | -50.469 | 2.02 | 1.64769 / 33.8 | element 5 |
| 10 | 41.218 | 6.519 | air |  |
| 11 | 85.053 | 3.636 | 1.834 / 37.2 | element 6 |
| 12 | -1906.667 | 4.097 | air |  |
| 13 | 193.969 | 2.525 | 1.58913 / 61.2 | element 7 |
| 14 | 654.721 | 39.395121 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.39 | mm | 0.158 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12 of the patent changes with the object distance. The patent prints this
  space as a range, down to a magnification of about -0.1, but not how far away the object is. The
  lens is given at infinity only.
