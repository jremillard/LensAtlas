# Wide-angle lens, 11 elements, 1 mm, f/3.6

- lens: US4436382A/embodiment-4
- source: US4436382A
- example: Embodiment 4, in text.md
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
| 1 | 2.044 | 0.4525 | 1.497 / 81.61 | element 1 |
| 2 | 4.9265 | 0.0048 | air |  |
| 3 | 1.0532 | 0.0606 | 1.7725 / 49.66 | element 2 |
| 4 | 0.6741 | 0.4525 | air |  |
| 5 | 2.5695 | 0.0485 | 1.7725 / 49.66 | element 3 |
| 6 | 0.7388 | 0.2141 | air |  |
| 7 | -63.9498 | 0.0929 | 1.6935 / 53.23 | element 4 |
| 8 | -4.5088 | 0.0048 | air |  |
| 9 | 1.0581 | 0.0485 | 1.6583 / 57.44 | element 5 |
| 10 | 0.5869 | 0.2303 | air |  |
| 11 | infinity | 0.0485 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.0202 | air |  |
| 13 | 1.2239 | 0.0404 | 1.713 / 53.84 | element 6 |
| 14 | 0.5775 | 0.4242 | 1.64769 / 33.8 | element 7 |
| 15 | -1.1416 | 0.0808 | air |  |
| 16 | -2.1317 | 0.4242 | 1.72342 / 38.03 | element 8 |
| 17 | -0.5082 | 0.0485 | 1.80518 / 25.43 | element 9 |
| 18 | 2.8444 | 0.0404 | air |  |
| 19 | -2.8049 | 0.1414 | 1.61484 / 51.17 | element 10 |
| 20 | -0.7913 | 0.0048 | air |  |
| 21 | -48.2415 | 0.1091 | 1.60738 / 56.81 | element 11 |
| 22 | -1.3529 | 1.977904 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 6.681 | mm | 0.0534 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 6.99 | mm | 0.0559 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
