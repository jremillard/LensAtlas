# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4390250A/embodiment-4
- source: US4390250A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.285 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.479 | 8.8 | 1.7725 / 49.66 | element 1 |
| 2 | 68.701 | 3.81 | air |  |
| 3 | -264.501 | 2.93 | 1.78472 / 25.71 | element 2 |
| 4 | 79.532 | 4.99 | air |  |
| 5 | 67.07 | 5.86 | 1.734 / 51.49 | element 3 |
| 6 | -186.309 | 6.57 | air |  |
| 7 | -130.201 | 5.86 | 1.71736 / 29.51 | element 4 |
| 8 | -167.036 | 10.62 | air |  |
| 9 | -18.965 | 3.52 | 1.7552 / 27.51 | element 5 |
| 10 | -40.583 | 2.63 | air |  |
| 11 | -153.974 | 10.26 | 1.80518 / 25.43 | element 6 |
| 12 | -57.795 | 35.629773 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number and the field are the one the patent names for the invention as a whole, not next to
  the table.
