# Reproduction lens, 6 elements, 169.15 mm, f/6

- lens: US4997265A/embodiment-11
- source: US4997265A
- example: Embodiment 11, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 169.15
- f_number: 6
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 169.15 mm at f/6,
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
| 1 | -63.853 | 3 | 1.56732 / 42.8 | element 1 |
| 2 | -6774.222 | 3.98 | air |  |
| 3 | 173.988 | 9.12 | 1.7433 / 49.2 | element 2 |
| 4 | -74.2 | 8.57 | air |  |
| 5 | -49.126 | 10.03 | 1.78472 / 25.7 | element 3 |
| 6 | -66.698 | 0.3 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 66.698 | 10.03 | 1.78472 / 25.7 | element 4 |
| 9 | 49.126 | 9.774 | air |  |
| 10 | 74.2 | 9.12 | 1.7433 / 49.2 | element 5 |
| 11 | -173.988 | 2.777 | air |  |
| 12 | 6774.222 | 3 | 1.56732 / 42.8 | element 6 |
| 13 | 63.853 | 147.967407 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 169.15 | mm | 0.677 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 4, 9, 11 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
