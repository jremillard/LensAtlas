# Telephoto lens, 4 elements, 100.09 mm, f/6.7

- lens: US6212016B1/table-6
- source: US6212016B1
- example: Table 6, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.09
- f_number: 6.7
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogako Kogyo Kabushiki Kaisha from the patent "Telescopic objective lens
system". It has 4 elements with spherical surfaces only. The focal length is 100.09 mm at f/6.7,
with a half field of 2.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.838 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | -60.104 | 1.5 | 1.56732 / 42.8 | element 2 |
| 3 | -767.18 | 82.55 | air |  |
| 4 | -329.03 | 0.7 | 1.54814 / 45.8 | element 3 |
| 5 | 17.535 | 1.22 | air |  |
| 6 | 19.589 | 1.2 | 1.6516 / 58.5 | element 4 |
| 7 | -95.574 | 47.839353 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.09 | mm | 0.4 | printed | lens table of Table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 47.84 | mm | 0.191 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
