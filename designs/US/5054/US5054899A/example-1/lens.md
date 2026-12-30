# Camera lens, 7 elements, 100 mm, f/2

- lens: US5054899A/example-1
- source: US5054899A
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Medium telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 12.2
degrees.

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
| 1 | 42.277 | 10.355 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.202 | air |  |
| 3 | 36.768 | 6.567 | 1.618 / 63.4 | element 2 |
| 4 | 75.567 | 7.143 | air |  |
| 5 | -417.542 | 2.021 | 1.6398 / 34.5 | element 3 |
| 6 | 23.661 | 21.468 | air |  |
| 7 | 52.924 | 6.516 | 1.834 / 37.2 | element 4 |
| 8 | -52.924 | 1.303 | air |  |
| 9 | -58.721 | 2.021 | 1.68893 / 31.1 | element 5 |
| 10 | 36.54 | 6.243 | air |  |
| 11 | 58.045 | 3.576 | 1.834 / 37.2 | element 6 |
| 12 | 177.301 | 5.142 | air |  |
| 13 | 202.052 | 2.526 | 1.58913 / 61.2 | element 7 |
| 14 | 734.879 | 39.902037 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.91 | mm | 0.16 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12 of the patent changes with the object distance. The patent prints this
  space as a range, down to a magnification of about -0.1, but not how far away the object is. The
  lens is given at infinity only.
