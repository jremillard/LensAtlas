# Telephoto lens, 8 elements, 291 mm, f/4.1

- lens: US7715116B2/embodiment-2
- source: US7715116B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 291 mm at f/4.1, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.18 | 7.73 | 1.48749 / 70.2 | element 1 |
| 2 | 26148.242 | 0.5 | air |  |
| 3 | 75.811 | 12.5 | 1.43875 / 95 | element 2 |
| 4 | -943.831 | 2.59 | air |  |
| 5 | -780.669 | 5 | 1.8044 / 39.6 | element 3 |
| 6 | 359.299 | 35.11 | air |  |
| 7 | 60.388 | 2.5 | 1.744 / 44.8 | element 4 |
| 8 | 32.935 | 9.96 | 1.497 / 81.6 | element 5 |
| 9 | 554.073 | 8 | air |  |
| 10 | -507.788 | 4.62 | 1.80518 / 25.4 | element 6 |
| 11 | -90.138 | 2 | 1.57135 / 53 | element 7 |
| 12 | 41.762 | 54.92 | air |  |
| 13 | -53.532 | 4 | 1.80518 / 25.4 | element 8 |
| 14 | -49.805 | 85.933271 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291 | mm | 1.16 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 85.97 | mm | 0.344 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 9, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
