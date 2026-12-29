# Projection lens, 4 elements, 1 mm, f/4

- lens: US4370032A/embodiment-3
- source: US4370032A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projection lens". It has 4 elements
with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3954 | 0.0883 | 1.69401 / 54.8 | element 1 |
| 2 | -4.8358 | 0.0616 | air |  |
| 3 | -0.6683 | 0.0254 | 1.61686 / 37 | element 2 |
| 4 | 0.3473 | 0.0631 | air |  |
| 5 | -3.9209 | 0.0393 | 1.70443 / 30.1 | element 3 |
| 6 | 0.3719 | 0.1654 | 1.81077 / 40.9 | element 4 |
| 7 | -0.578 | 0.808997 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
