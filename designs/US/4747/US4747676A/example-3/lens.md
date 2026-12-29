# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4747676A/example-3
- source: US4747676A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asashi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle seven-element lens
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.658 | 4.19 | 1.713 / 53.8 | element 1 |
| 2 | 44.519 | 27.78 | air |  |
| 3 | -72.643 | 4.97 | 1.80518 / 25.4 | element 2 |
| 4 | -164.786 | 2.12 | air |  |
| 5 | -807.72 | 12.91 | 1.7725 / 49.7 | element 3 |
| 6 | -88.032 | 8.62 | air |  |
| 7 | 62.425 | 11.77 | 1.7495 / 35.3 | element 4 |
| 8 | 277.121 | 26.9 | air |  |
| 9 | -207.277 | 5.23 | 1.80518 / 25.4 | element 5 |
| 10 | 64.733 | 3.06 | air |  |
| 11 | 941.65 | 6.38 | 1.7725 / 49.7 | element 6 |
| 12 | -64.264 | 0.34 | air |  |
| 13 | 51.815 | 7.19 | 1.65844 / 50.9 | element 7 |
| 14 | 62.775 | 102.745236 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -127.5 | mm | 1.02 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
