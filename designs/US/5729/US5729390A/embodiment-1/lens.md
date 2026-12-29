# Telephoto lens, 4 elements, 99.988 mm, f/6.6

- lens: US5729390A/embodiment-1
- source: US5729390A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.988
- f_number: 6.6
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens system". It
has 4 elements with spherical surfaces only. The focal length is 99.988 mm at f/6.6, with a half
field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.096 | 2.245 | 1.43875 / 94.97 | element 1 |
| 2 | -44.096 | 0.379 | air |  |
| 3 | -46.763 | 1.559 | 1.734 / 51.5 | element 2 |
| 4 | -213.237 | 45.239 | air |  |
| 5 | 18.497 | 1.871 | 1.5924 / 68.3 | element 3 |
| 6 | -42.398 | 2.024 | air |  |
| 7 | -27.933 | 1.372 | 1.51823 / 59 | element 4 |
| 8 | 15.647 | 49.292126 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.988 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
