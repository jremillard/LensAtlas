# Telephoto lens, 4 elements, 37.09 mm, f/4

- lens: US6735385B2/embodiment-1
- source: US6735385B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.09
- f_number: 4
- half_field_deg: 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by PENTAX Corporation from the patent "Viewing apparatus having a photographing
system". It has 4 elements with spherical surfaces only. The focal length is 37.09 mm at f/4, with a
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
| 1 | 20.848 | 2.3 | 1.51633 / 64.1 | element 1 |
| 2 | -21.287 | 1.2 | 1.62004 / 36.3 | element 2 |
| 3 | 1382.836 | 10 | air |  |
| 4 | 10.975 | 1.5 | 1.56384 / 60.7 | element 3 |
| 5 | 27.139 | 2 | air |  |
| 6 | 10.799 | 1.2 | 1.59551 / 39.2 | element 4 |
| 7 | 6.5 | 12.572 | air |  |
| 8 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 9 | infinity | 5 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.499683 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.09 | mm | 0.148 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
