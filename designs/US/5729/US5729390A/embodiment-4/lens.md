# Telephoto lens, 4 elements, 99.995 mm, f/6.4

- lens: US5729390A/embodiment-4
- source: US5729390A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.995
- f_number: 6.4
- half_field_deg: 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens system". It
has 4 elements with spherical surfaces only. The focal length is 99.995 mm at f/6.4, with a half
field of 4.6 degrees.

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
| 1 | 34.02 | 2.237 | 1.43875 / 94.97 | element 1 |
| 2 | -48.758 | 0.929 | air |  |
| 3 | -49.7 | 1.553 | 1.713 / 53.9 | element 2 |
| 4 | infinity | 43.015 | air |  |
| 5 | 20.501 | 1.367 | 1.497 / 81.6 | element 3 |
| 6 | -35.411 | 3.063 | air |  |
| 7 | -22.647 | 0.932 | 1.48749 / 70.2 | element 4 |
| 8 | 22.647 | 48.215192 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.995 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
