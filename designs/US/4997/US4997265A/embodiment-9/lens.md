# Reproduction lens, 6 elements, 168.51 mm, f/6

- lens: US4997265A/embodiment-9
- source: US4997265A
- example: Embodiment 9, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 168.51
- f_number: 6
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 168.51 mm at f/6,
with a half field of 16.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.714 | 3.417 | 1.70154 / 41.1 | element 1 |
| 2 | -338.595 | 4.413 | air |  |
| 3 | 321.739 | 10.328 | 1.6935 / 53.3 | element 2 |
| 4 | -59.491 | 7.514 | air |  |
| 5 | -41.37 | 9.117 | 1.7552 / 27.5 | element 3 |
| 6 | -51.481 | 0.558 | air |  |
| 7 | infinity | 0.558 | air | stop |
| 8 | 51.481 | 9.117 | 1.7552 / 27.5 | element 4 |
| 9 | 41.37 | 8.922 | air |  |
| 10 | 59.491 | 10.328 | 1.6935 / 53.3 | element 5 |
| 11 | -321.739 | 3.005 | air |  |
| 12 | 338.595 | 3.417 | 1.70154 / 41.1 | element 6 |
| 13 | 58.714 | 149.031593 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 168.51 | mm | 0.674 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 4, 9, 11 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
