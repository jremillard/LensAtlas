# Telephoto lens, 4 elements, 100 mm, f/6.4

- lens: US5729390A/embodiment-3
- source: US5729390A
- example: Embodiment 3, in text.md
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
| 1 | 44.056 | 2.253 | 1.497 / 81.6 | element 1 |
| 2 | -48.272 | 1.252 | air |  |
| 3 | -48.662 | 1.564 | 1.72916 / 54.7 | element 2 |
| 4 | 457.557 | 45.664 | air |  |
| 5 | 55.159 | 1.502 | 1.5924 / 68.3 | element 3 |
| 6 | -32.117 | 2.006 | air |  |
| 7 | -26.295 | 0.939 | 1.51454 / 54.7 | element 4 |
| 8 | 98.074 | 62.39774 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
