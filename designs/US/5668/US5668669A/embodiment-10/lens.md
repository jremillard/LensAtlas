# Camera lens, 7 elements, 28.9 mm, f/2.88

- lens: US5668669A/embodiment-10
- source: US5668669A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.9
- f_number: 2.88
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Compact wide-angle objective lens". It has 7
elements with spherical surfaces only. The focal length is 28.9 mm at f/2.88, with a half field of
36.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8 | 1.5 | 1.58913 / 61.2 | element 1 |
| 2 | 9.3309 | 3.1 | air |  |
| 3 | 13.9124 | 3.9 | 1.79668 / 45.4 | element 2 |
| 4 | -29.757 | 1.1 | 1.60342 / 38.1 | element 3 |
| 5 | 17.4563 | 2.6 | air |  |
| 6 | infinity | 2.4 | air | stop |
| 7 | 49.4089 | 3.6 | 1.79668 / 45.4 | element 4 |
| 8 | -10.5646 | 1 | 1.6727 / 32.2 | element 5 |
| 9 | 35.7839 | 1.4 | air |  |
| 10 | -47.3829 | 3.3 | 1.79668 / 45.4 | element 6 |
| 11 | -13.1267 | 1.6 | air |  |
| 12 | -9.9212 | 2 | 1.60432 / 38.1 | element 7 |
| 13 | -15.672 | 21.956961 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.9 | mm | 0.116 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 21.94 | mm | 0.0878 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
