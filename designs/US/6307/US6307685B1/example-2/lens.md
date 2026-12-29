# Zoom lens, 10 elements, 6.7 to 18.9 mm, f/2.8 to 3.04

- lens: US6307685B1/example-2
- source: US6307685B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 18.9
- f_number: 2.8 to 3.04
- half_field_deg: 28.7 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 6.7 to 18.9 mm at f/2.8 to 3.04, with a half field of 28.7 to
10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 2.8 | 28.7 | 1.6 | 14.42 | 4.14 | 4.98164 |
| 2 | 11.3 | 2.96 | 17.4 | 6.82 | 8.34 | 5 | 4.963589 |
| 3 | 18.9 | 3.04 | 10.6 | 11.4 | 3.39 | 5.37 | 4.93407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.929 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 24.485 | 4.8 | 1.62299 / 58.2 | element 2 |
| 3 | -167.219 | 0.2 | air |  |
| 4 | 18.516 | 2.7 | 1.62299 / 58.2 | element 3 |
| 5 | 37.352 | d5 | air |  |
| 6 | 86.556 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 7.25 | 2.9 | air |  |
| 8 | -87.71 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 8.429 | 0.5 | air |  |
| 10 | 8.874 | 2.2 | 1.84666 / 23.8 | element 6 |
| 11 | 70.329 | d11 | air |  |
| 12 | 6.933 | 2.2 | 1.744 / 44.8 | element 7 |
| 13 | -29.15 | 0.5 | air |  |
| 14 | -10.96 | 0.8 | 1.80518 / 25.4 | element 8 |
| 15 | 8.084 | 0.9 | air |  |
| 16 | 165.105 | 2 | 1.72916 / 54.7 | element 9 |
| 17 | -11.338 | 0.2 | air |  |
| 18 | 22.88 | 1.9 | 1.72916 / 54.7 | element 10 |
| 19 | -22.88 | d19 | air |  |
| 20 | infinity | 1 | 1.52 / 65 |  |
| 21 | infinity | 0 | air |  |
| 22 | infinity | 1.89 | 1.5488 / 67 |  |
| 23 | infinity | 0.2 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 18.9 | mm | 0.0756 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
