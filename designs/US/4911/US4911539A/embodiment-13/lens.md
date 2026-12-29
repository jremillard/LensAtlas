# Camera lens, 9 elements, 35.999 mm, f/3.6

- lens: US4911539A/embodiment-13
- source: US4911539A
- example: Embodiment 13, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.999
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 35.999 mm at f/3.6.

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
| 1 | 20.743 | 3.3 | 1.6228 / 57 | element 1 |
| 2 | 31.522 | 2.5 | air |  |
| 3 | -18 | 2.5 | 1.76684 / 46.8 | element 2 |
| 4 | 14.722 | 6 | 1.56384 / 60.8 | element 3 |
| 5 | -19.751 | 0.6 | air |  |
| 6 | 33.66 | 4.5 | 1.62041 / 60.3 | element 4 |
| 7 | -20.547 | 1.5 | 1.86074 / 23 | element 5 |
| 8 | -28.621 | 2.39 | air |  |
| 9 | -100 | 1.2 | 1.6727 / 32.2 | element 6 |
| 10 | -45.14 | 12.2785 | air |  |
| 11 | -32.208 | 2.7 | 1.80384 / 33.9 | element 7 |
| 12 | -15.919 | 1.8 | air |  |
| 13 | -15.418 | 1.2 | 1.80218 / 44.7 | element 8 |
| 14 | -34.672 | 2.1 | air |  |
| 15 | -15.712 | 1.3 | 1.80218 / 44.7 | element 9 |
| 16 | -75.859 | 9.062617 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.9992 | mm | 0.144 | printed | lens table of Embodiment 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.07 | mm | 0.0363 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
