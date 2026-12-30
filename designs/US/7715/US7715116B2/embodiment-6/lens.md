# Telephoto lens, 8 elements, 292.2 mm, f/4.1

- lens: US7715116B2/embodiment-6
- source: US7715116B2
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.2
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 292.2 mm at f/4.1, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.5 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.256 | 8.28 | 1.48749 / 70.2 | element 1 |
| 2 | 7306.498 | 0.5 | air |  |
| 3 | 89.289 | 12.15 | 1.43875 / 95 | element 2 |
| 4 | -340.63 | 2.29 | air |  |
| 5 | -369.528 | 5 | 1.79952 / 42.2 | element 3 |
| 6 | 345.506 | 59.22 | air |  |
| 7 | 44.144 | 2.3 | 1.79952 / 42.2 | element 4 |
| 8 | 28.6 | 8.72 | 1.497 / 81.6 | element 5 |
| 9 | 769.111 | 7.5 | air |  |
| 10 | 208.986 | 5.92 | 1.80518 / 25.4 | element 6 |
| 11 | -71.396 | 2 | 1.744 / 44.8 | element 7 |
| 12 | 31.785 | 56.45 | air |  |
| 13 | -42.448 | 3.5 | 1.68893 / 31.1 | element 8 |
| 14 | -37.013 | 54.935916 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.2 | mm | 1.17 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54.91 | mm | 0.22 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 9, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
