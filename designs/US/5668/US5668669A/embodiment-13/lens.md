# Camera lens, 7 elements, 28.9 mm, f/2.88

- lens: US5668669A/embodiment-13
- source: US5668669A
- example: Embodiment 13, in text.md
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.842 | 1.5 | 1.59507 / 36.6 | element 1 |
| 2 | 8.441 | 2.998 | air |  |
| 3 | 10.9528 | 3.3 | 1.79668 / 27.8 | element 2 |
| 4 | 15.7309 | 1.354 | air |  |
| 5 | -449.9259 | 1 | 1.6727 / 40.5 | element 3 |
| 6 | 13.7678 | 2.5 | 1.80411 / 46.3 | element 4 |
| 7 | -117.2633 | 1.35 | air |  |
| 8 | infinity | 2.65 | air | stop |
| 9 | -24.4051 | 1 | 1.64831 / 38.4 | element 5 |
| 10 | 45.0605 | 2.973 | 1.84042 / 29.2 | element 6 |
| 11 | -12.1107 | 1.674 | air |  |
| 12 | -8.8483 | 1.5 | 1.59507 / 36.6 | element 7 |
| 13 | -18.9952 | 18.457783 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.9 | mm | 0.116 | printed | lens table of Embodiment 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 18.46 | mm | 0.0738 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
