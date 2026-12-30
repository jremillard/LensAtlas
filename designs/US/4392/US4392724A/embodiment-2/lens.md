# Telephoto lens, 9 elements, 105.187 mm, f/2.8

- lens: US4392724A/embodiment-2
- source: US4392724A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105.187
- f_number: 2.8
- half_field_deg: 11.61
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Lens system capable of short distance
photography". It has 9 elements with spherical surfaces only. The focal length is 105.187 mm at
f/2.8, with a half field of 11.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.605 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.669 | 4.15 | 1.76684 / 46.8 | element 1 |
| 2 | -533.176 | 0.7 | air |  |
| 3 | 29.357 | 6.7 | 1.79668 / 45.5 | element 2 |
| 4 | 84.686 | 2.05 | air |  |
| 5 | 204.175 | 3.3 | 1.7552 / 27.6 | element 3 |
| 6 | 23.623 | 14.4023 | air |  |
| 7 | -82.105 | 2.3 | 1.7552 / 27.6 | element 4 |
| 8 | 26.484 | 9.1 | 1.76684 / 46.8 | element 5 |
| 9 | -64.715 | 3 | air |  |
| 10 | -7971.249 | 4.3 | 1.713 / 54 | element 6 |
| 11 | -84.941 | 4.8129 | air |  |
| 12 | -822.692 | 4 | 1.59507 / 35.5 | element 7 |
| 13 | -35.108 | 2 | air |  |
| 14 | -32.776 | 1.8 | 1.79668 / 45.5 | element 8 |
| 15 | 51.278 | 1.8 | air |  |
| 16 | 43.213 | 5 | 1.59507 / 35.5 | element 9 |
| 17 | 168888.708 | 42.34549 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105.187 | mm | 0.421 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
