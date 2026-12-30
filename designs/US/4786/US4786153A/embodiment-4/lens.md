# Camera lens, 8 elements, 51.5 mm, f/2.86

- lens: US4786153A/embodiment-4
- source: US4786153A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.86
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture macro lens system". It
has 8 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.86, with a half
field of 22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.6 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.2176 | 2.5 | 1.72 / 50.25 | element 1 |
| 2 | -213.6049 | 0.15 | air |  |
| 3 | 18.286 | 3 | 1.7859 / 44.18 | element 2 |
| 4 | 29.1936 | 0.72 | air |  |
| 5 | 60.8301 | 1.24 | 1.58144 / 40.75 | element 3 |
| 6 | 14.7356 | 6.9 | air |  |
| 7 | -18.2868 | 2.74 | 1.7618 / 27.11 | element 4 |
| 8 | 278.6021 | 5.3 | 1.7725 / 49.66 | element 5 |
| 9 | -22.8068 | 0.15 | air |  |
| 10 | 43.1647 | 2.9111 | 1.72 / 50.25 | element 6 |
| 11 | -122.2355 | 0.727 | air |  |
| 12 | -5146.8708 | 1.4 | 1.51633 / 64.15 | element 7 |
| 13 | 30.3529 | 2.08 | air |  |
| 14 | -398.4014 | 2.41 | 1.58144 / 40.75 | element 8 |
| 15 | -53.695 | 38.49909 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
