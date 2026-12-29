# Zoom lens, 8 elements, 36 mm, f/3.4

- lens: US4733952A/embodiment-3
- source: US4733952A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.4
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 36 mm at f/3.4, with a half field of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.574 | 1.88 | 1.6968 / 55.5 | element 1 |
| 2 | 17.315 | 7.5 | air |  |
| 3 | -142.417 | 1.84 | 1.6968 / 55.5 | element 2 |
| 4 | 145.938 | 0.46 | air |  |
| 5 | 23.437 | 2.97 | 1.76182 / 26.6 | element 3 |
| 6 | 31.219 | 22.682 | air |  |
| 7 | 24.748 | 2.99 | 1.713 / 53.9 | element 4 |
| 8 | -712.429 | 1.98 | air |  |
| 9 | 17.213 | 3.1 | 1.713 / 53.9 | element 5 |
| 10 | 32.004 | 0.97 | air |  |
| 11 | -379.221 | 3 | 1.80518 / 25.5 | element 6 |
| 12 | 15.163 | 3.06 | air |  |
| 13 | 156.379 | 2.67 | 1.68893 / 31.2 | element 7 |
| 14 | -36.529 | 0.989 | air |  |
| 15 | 36.62 | 2.09 | 1.5168 / 64.2 | element 8 |
| 16 | 52.1 | 39.405145 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.35 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
