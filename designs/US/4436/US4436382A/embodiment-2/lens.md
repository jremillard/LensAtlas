# Wide-angle lens, 11 elements, 1 mm, f/3.6

- lens: US4436382A/embodiment-2
- source: US4436382A
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type super wide angle
lens system". It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/3.6,
with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8049 | 0.3838 | 1.48749 / 70.15 | element 1 |
| 2 | 4.7677 | 0.0048 | air |  |
| 3 | 0.9694 | 0.0606 | 1.788 / 47.43 | element 2 |
| 4 | 0.6688 | 0.3717 | air |  |
| 5 | 2.8333 | 0.0485 | 1.788 / 47.43 | element 3 |
| 6 | 0.7392 | 0.2424 | air |  |
| 7 | -168.352 | 0.1212 | 1.72916 / 54.68 | element 4 |
| 8 | -5.0737 | 0.0048 | air |  |
| 9 | 1.0862 | 0.0485 | 1.6425 / 58.37 | element 5 |
| 10 | 0.5335 | 0.202 | air |  |
| 11 | infinity | 0.0485 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.0202 | air |  |
| 13 | 1.1477 | 0.0404 | 1.72 / 50.25 | element 6 |
| 14 | 0.5962 | 0.4444 | 1.64769 / 33.8 | element 7 |
| 15 | -1.0896 | 0.0808 | air |  |
| 16 | -2.1998 | 0.4242 | 1.72342 / 38.03 | element 8 |
| 17 | -0.5297 | 0.0485 | 1.80518 / 25.43 | element 9 |
| 18 | 2.5968 | 0.0404 | air |  |
| 19 | -3.0715 | 0.1414 | 1.56965 / 49.33 | element 10 |
| 20 | -0.7457 | 0.0048 | air |  |
| 21 | -84.7385 | 0.101 | 1.60311 / 60.7 | element 11 |
| 22 | -1.3623 | 1.936664 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 5.715 | mm | 0.0457 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 7.172 | mm | 0.0574 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
