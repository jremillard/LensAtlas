# Telephoto lens, 4 elements, 99.88 mm, f/6.7

- lens: US6212016B1/embodiment-1
- source: US6212016B1
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.88
- f_number: 6.7
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogako Kogyo Kabushiki Kaisha from the patent "Telescopic objective lens
system". It has 4 elements with spherical surfaces only. The focal length is 99.88 mm at f/6.7, with
a half field of 2.5 degrees.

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
| 1 | 49.284 | 2 | 1.51633 / 64.1 | element 1 |
| 2 | -109.887 | 0.1 | air |  |
| 3 | -99.927 | 1.5 | 1.62004 / 36.3 | element 2 |
| 4 | 251.14 | 50 | air |  |
| 5 | 33.451 | 1.2 | 1.497 / 81.6 | element 3 |
| 6 | -31.757 | 1.76 | air |  |
| 7 | -27.19 | 0.8 | 1.51633 / 64.1 | element 4 |
| 8 | 60.567 | 57.926615 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.88 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 57.93 | mm | 0.232 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
