# Camera lens, 9 elements, 30.9 mm, f/2.88

- lens: US7715118B2/embodiment-3
- source: US7715118B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 2.88
- half_field_deg: 25.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Macro lens system". It has 9 elements with
spherical surfaces only. The focal length is 30.9 mm at f/2.88, with a half field of 25.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.5 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.001 | 3.29 | 1.80518 / 25.4 | element 1 |
| 2 | 91.981 | 0.1 | air |  |
| 3 | 38.242 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 12.571 | 15 | air |  |
| 5 | 29.83 | 6.39 | 1.7725 / 49.6 | element 3 |
| 6 | -18.128 | 1.4 | 1.53172 / 48.9 | element 4 |
| 7 | 71.064 | 5.32 | air |  |
| 8 | -21.452 | 1.94 | 1.74 / 27.8 | element 5 |
| 9 | 44.331 | 1.16 | air |  |
| 10 | -216.306 | 3.07 | 1.6968 / 55.5 | element 6 |
| 11 | -20.697 | 0.3 | air |  |
| 12 | 49.175 | 2.95 | 1.7725 / 49.6 | element 7 |
| 13 | -48.49 | 1 | air |  |
| 14 | -127.799 | 1.5 | 1.8044 / 39.6 | element 8 |
| 15 | 39.069 | 0.98 | air |  |
| 16 | 60.964 | 3.42 | 1.58144 / 40.7 | element 9 |
| 17 | -45.244 | 37.001303 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37 | mm | 0.148 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 13 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
