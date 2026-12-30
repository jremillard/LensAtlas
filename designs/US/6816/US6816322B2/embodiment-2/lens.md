# Telephoto lens, 5 elements, 899.71 mm, f/9

- lens: US6816322B2/embodiment-2
- source: US6816322B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 899.71
- f_number: 9
- half_field_deg: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by PENTAX Corporation from the patent "Cemented lens group". It has 5 elements with
spherical surfaces only. The focal length is 899.71 mm at f/9, with a half field of 1.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 374.129 | 10 | 1.5163 / 64.1 | element 1 |
| 2 | 195.89 | 0.1 | 1.356 / 34.4 | element 2 |
| 3 | 195.89 | 12.5 | 1.4388 / 95 | element 3 |
| 4 | -579.852 | 0.1 | 1.356 / 34.4 | element 4 |
| 5 | -579.852 | 10 | 1.5174 / 52.4 | element 5 |
| 6 | -1968.229 | 878.557807 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 899.71 | mm | 3.6 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 878.61 | mm | 3.51 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
