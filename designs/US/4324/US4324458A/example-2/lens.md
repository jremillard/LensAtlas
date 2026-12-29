# Telephoto lens, 5 elements, 100 mm, f/5.6

- lens: US4324458A/example-2
- source: US4324458A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Tele-objective lens with a movable
sub-group for focusing". It has 5 elements with spherical surfaces only. The focal length is 100 mm
at f/5.6, with a half field of 4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.1688 | 1.424 | 1.69895 / 30.1 | element 1 |
| 2 | 17.7817 | 0.946 | air |  |
| 3 | 18.4847 | 2.902 | 1.58913 / 61.1 | element 2 |
| 4 | -6059.6105 | 25.502 | air |  |
| 5 | 10.4502 | 1.356 | 1.58913 / 61.1 | element 3 |
| 6 | 9.338 | 2.729 | air |  |
| 7 | 31.6054 | 1.21 | 1.69895 / 30.1 | element 4 |
| 8 | 110.662 | 0.542 | 1.713 / 53.9 | element 5 |
| 9 | 19.9742 | 43.772684 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
