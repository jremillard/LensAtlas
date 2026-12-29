# Telephoto lens, 4 elements, 100 mm, f/6.7

- lens: US5973859A/embodiment-4
- source: US5973859A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.7
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Apochromatic lens system".
It has 4 elements with spherical surfaces only. The focal length is 100 mm at f/6.7, with a half
field of 2.5 degrees.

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
| 1 | 49.968 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | -42.134 | 0.1 | air |  |
| 3 | -42.707 | 1.5 | 1.54072 / 47.2 | element 2 |
| 4 | 391.858 | 64.22 | air |  |
| 5 | -19.353 | 0.7 | 1.51633 / 64.1 | element 3 |
| 6 | -45.95 | 0.04 | air |  |
| 7 | 161.052 | 1 | 1.43875 / 95 | element 4 |
| 8 | -24.637 | 50.584168 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 50.58 | mm | 0.202 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
