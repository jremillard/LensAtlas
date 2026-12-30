# Telephoto lens, 5 elements, 599.84 mm, f/6

- lens: US6816322B2/embodiment-6
- source: US6816322B2
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 599.84
- f_number: 6
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by PENTAX Corporation from the patent "Cemented lens group". It has 5 elements with
spherical surfaces only. The focal length is 599.84 mm at f/6, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 324.396 | 12 | 1.4388 / 95 | element 1 |
| 2 | -227.303 | 0 | 1.356 / 34.4 | element 2 |
| 3 | -231.242 | 8 | 1.5174 / 52.4 | element 3 |
| 4 | -1290.3 | 419.3 | air |  |
| 5 | 85.415 | 6 | 1.497 / 81.6 | element 4 |
| 6 | -178.281 | 12.5 | air |  |
| 7 | -120.133 | 4 | 1.4875 / 70.2 | element 5 |
| 8 | 83.902 | 183.596633 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 599.84 | mm | 2.4 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 183.6 | mm | 0.734 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
