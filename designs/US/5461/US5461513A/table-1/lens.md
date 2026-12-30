# Telephoto lens, 10 elements, 200 mm, f/2.8

- lens: US5461513A/table-1
- source: US5461513A
- example: Table 1, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 2.8
- half_field_deg: 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image stabilizing
apparatus". It has 10 elements with spherical surfaces only. The focal length is 200 mm at f/2.8,
with a half field of 6.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.414 | 8.84 | 1.48749 / 70.2 | element 1 |
| 2 | -297.975 | 0.2 | air |  |
| 3 | 47.426 | 11.74 | 1.56907 / 71.3 | element 2 |
| 4 | 155.076 | 0.5 | air |  |
| 5 | 45.365 | 7.08 | 1.56907 / 71.3 | element 3 |
| 6 | 80.705 | 2 | air |  |
| 7 | 142.66 | 2.5 | 1.62588 / 35.7 | element 4 |
| 8 | 29.214 | 24.11 | air |  |
| 9 | 373.239 | 3.2 | 1.783 / 36.1 | element 5 |
| 10 | -127.548 | 2 | 1.7725 / 49.6 | element 6 |
| 11 | 63.192 | 16.84 | air |  |
| 12 | -107.766 | 2 | 1.51633 / 64.1 | element 7 |
| 13 | 1895.17 | 13.74 | air |  |
| 14 | -30.559 | 2 | 1.48749 / 70.2 | element 8 |
| 15 | -34.201 | 12.24 | air |  |
| 16 | -263.495 | 3.72 | 1.48749 / 70.2 | element 9 |
| 17 | -63.294 | 23.81 | air |  |
| 18 | 82.536 | 5 | 1.48749 / 70.2 | element 10 |
| 19 | -541.377 | 55.009947 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Table 3 prints the same lens for the second embodiment, with 8.81 mm instead of 8.84 mm for the
  first lens. The focal length does not tell which is right.
