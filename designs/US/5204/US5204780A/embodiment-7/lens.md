# Reproduction lens, 3 elements, 180 mm, f/10

- lens: US5204780A/embodiment-7
- source: US5204780A
- example: Embodiment 7, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- f_number: 10
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for a copying
machine". It has 3 elements with spherical surfaces only. The focal length is 180 mm at f/10, with a
half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.53 | 7.2 | 1.72 / 42 | element 1 |
| 2 | 150.02 | 1.58 | air |  |
| 3 | -799.62 | 2.3 | 1.584 / 31 | element 2 |
| 4 | 27.85 | 14.21 | air |  |
| 5 | 173.54 | 4 | 1.6201 / 49.8 | element 3 |
| 6 | -211.04 | 151.520055 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
