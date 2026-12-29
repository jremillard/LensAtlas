# Camera lens, 6 elements, 100 mm, f/2

- lens: US4950055A/embodiment-4
- source: US4950055A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus type wide angle lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.244 | 4.17 | 1.5186 / 69.9 | element 1 |
| 2 | 40.656 | 38.89 | air |  |
| 3 | 89.566 | 19.44 | 1.79668 / 45.4 | element 2 |
| 4 | -67.455 | 5.56 | 1.54814 / 45.9 | element 3 |
| 5 | 2808.694 | 16.67 | air |  |
| 6 | -90.951 | 5.28 | 1.80518 / 25.4 | element 4 |
| 7 | 126.125 | 6.11 | air |  |
| 8 | -168.059 | 11.11 | 1.7481 / 52.3 | element 5 |
| 9 | -61.94 | 0.28 | air |  |
| 10 | 313.415 | 10 | 1.6968 / 55.6 | element 6 |
| 11 | -144.889 | 105.591267 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 105.591 | mm | 0.422 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the second and the third lens group.
