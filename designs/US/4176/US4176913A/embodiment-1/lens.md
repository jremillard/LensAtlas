# Camera lens, 9 elements, 200 mm, f/2

- lens: US4176913A/embodiment-1
- source: US4176913A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Telephoto lens with large relative aperture".
It has 9 elements with spherical surfaces only. The focal length is 200 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.5 | 14 | 1.50032 / 81.9 | element 1 |
| 2 | -491.363 | 0.3 | air |  |
| 3 | 112.869 | 15.5 | 1.50032 / 81.9 | element 2 |
| 4 | -610 | 0.65 | air |  |
| 5 | -483 | 5 | 1.7552 / 27.5 | element 3 |
| 6 | 432.252 | 40.673 | air |  |
| 7 | -393 | 7.5 | 1.79504 / 28.4 | element 4 |
| 8 | -125 | 2.6 | 1.4645 / 65.8 | element 5 |
| 9 | 330 | 21.5 | air |  |
| 10 | -161.181 | 3.4 | 1.4645 / 65.8 | element 6 |
| 11 | 64.939 | 22.201 | air |  |
| 12 | 138.5 | 7 | 1.6968 / 55.6 | element 7 |
| 13 | -184 | 2 | 1.69895 / 30 | element 8 |
| 14 | 184 | 7 | 1.6968 / 55.6 | element 9 |
| 15 | -132.984 | 95.268131 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
