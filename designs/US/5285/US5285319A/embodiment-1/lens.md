# Reproduction lens, 6 elements, 100 mm, f/4.5

- lens: US5285319A/embodiment-1
- source: US5285319A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Scanner lens for reading". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of
19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.173 | 8.64 | 1.755 / 52.3 | element 1 |
| 2 | 100.819 | 2.23 | air |  |
| 3 | 30.496 | 7.2 | 1.67 / 57.3 | element 2 |
| 4 | 134.015 | 1.92 | 1.65412 / 39.7 | element 3 |
| 5 | 21.138 | 26.82 | air |  |
| 6 | -24.125 | 1.94 | 1.71736 / 29.5 | element 4 |
| 7 | -332.004 | 5.99 | 1.7865 / 50 | element 5 |
| 8 | -32.291 | 5.74 | air |  |
| 9 | -255.01 | 14.05 | 1.874 / 35.3 | element 6 |
| 10 | -67.908 | 52.296103 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 98 | mm | 0.784 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
