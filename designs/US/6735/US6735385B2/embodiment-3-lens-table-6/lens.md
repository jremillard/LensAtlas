# Telephoto lens, 4 elements, 37.06 mm, f/4

- lens: US6735385B2/embodiment-3-lens-table-6
- source: US6735385B2
- example: Embodiment 3 lens table 6, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.06
- f_number: 4
- half_field_deg: 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by PENTAX Corporation from the patent "Viewing apparatus having a photographing
system". It has 4 elements with spherical surfaces only. The focal length is 37.06 mm at f/4, with a
half field of 4.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.637 | 2.5 | 1.497 / 81.6 | element 1 |
| 2 | -16.82 | 0.2 | air |  |
| 3 | -16.253 | 1.2 | 1.54072 / 47.2 | element 2 |
| 4 | 341.443 | 14.581 | air |  |
| 5 | 11.454 | 1.5 | 1.58913 / 61.2 | element 3 |
| 6 | 23.116 | 1.167 | air |  |
| 7 | 10.328 | 1.2 | 1.56732 / 42.8 | element 4 |
| 8 | 6.5 | 9.175 | air |  |
| 9 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 5 | air |  |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.499701 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.06 | mm | 0.148 | printed | lens table of Embodiment 3 lens table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | lens table of Embodiment 3 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
