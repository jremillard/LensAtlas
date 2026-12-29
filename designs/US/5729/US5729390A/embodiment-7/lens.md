# Telephoto lens, 4 elements, 100 mm, f/6.4

- lens: US5729390A/embodiment-7
- source: US5729390A
- example: Embodiment 7, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.4
- half_field_deg: 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens system". It
has 4 elements with spherical surfaces only. The focal length is 100 mm at f/6.4, with a half field
of 4.6 degrees.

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
| 1 | 40.571 | 1.564 | 1.713 / 53.9 | element 1 |
| 2 | 24.388 | 0.063 | air |  |
| 3 | 24.805 | 2.503 | 1.43875 / 94.97 | element 2 |
| 4 | -414.601 | 47.663 | air |  |
| 5 | -80.117 | 1.376 | 1.5924 / 68.3 | element 3 |
| 6 | -22.98 | 4.38 | air |  |
| 7 | -19.566 | 0.938 | 1.51742 / 52.4 | element 4 |
| 8 | -49.675 | 54.099074 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
