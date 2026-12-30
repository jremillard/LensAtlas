# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4390251A/embodiment-1
- source: US4390251A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic objectives of relatively large
aperture". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6191 | 0.0617 | 1.60311 / 60.7 | element 1 |
| 2 | -15.3974 | 0.0029 | air |  |
| 3 | 0.3784 | 0.0612 | 1.6968 / 55.5 | element 2 |
| 4 | 0.6367 | 0.0155 | air |  |
| 5 | 2.7059 | 0.0435 | 1.59551 / 39.2 | element 3 |
| 6 | 0.2779 | 0.183 | air |  |
| 7 | -0.2662 | 0.0156 | 1.59551 / 39.2 | element 4 |
| 8 | 3.4723 | 0.067 | 1.6968 / 55.5 | element 5 |
| 9 | -0.3244 | 0.0029 | air |  |
| 10 | -3.7721 | 0.0399 | 1.7725 / 49.6 | element 6 |
| 11 | -0.8265 | 0.762114 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprint corrected: the thickness of surface 7 is printed as 0.156 and taken as 0.0156. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
- Stop: the text puts it between surfaces 6 and 7 (between the two groups), but does not print the
  distance.
