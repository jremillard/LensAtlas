# Telephoto lens, 17 elements, 292.32 mm, f/4.01

- lens: US9547161B2/example-1
- source: US9547161B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.32
- f_number: 4.01
- half_field_deg: 2.185
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 17 elements with spherical surfaces only. The focal length
is 292.32 mm at f/4.01, with a half field of 2.185 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.185 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 259.889 | 6.34 | 1.48749 / 70.23 | element 1 |
| 2 | -573.469 | 23 | air |  |
| 3 | 59.198 | 12.89 | 1.497 / 81.54 | element 2 |
| 4 | -598.39 | 0.1 | air |  |
| 5 | -1538.065 | 2 | 1.83481 / 42.71 | element 3 |
| 6 | 159.68 | 40 | air |  |
| 7 | 47.697 | 2 | 1.79952 / 42.22 | element 4 |
| 8 | 30.97 | 8.18 | 1.43875 / 94.93 | element 5 |
| 9 | 4914.671 | 1.6 | air |  |
| 10 | 130.449 | 5.39 | 1.7552 / 27.51 | element 6 |
| 11 | -61.733 | 2 | 1.91082 / 35.25 | element 7 |
| 12 | 149.01 | 2.36 | air |  |
| 13 | infinity | 1.81 | air |  |
| 14 | -377.736 | 1.5 | 1.79952 / 42.22 | element 8 |
| 15 | 575.945 | 8.25 | air |  |
| 16 | infinity | 6 | air |  |
| 17 | 368.821 | 2.2 | 1.84666 / 23.78 | element 9 |
| 18 | -118.108 | 0.1 | air |  |
| 19 | -109.311 | 0.9 | 1.80139 / 45.45 | element 10 |
| 20 | 41.551 | 28.18 | air |  |
| 21 | 39.876 | 1 | 1.92286 / 18.9 | element 11 |
| 22 | 23.568 | 5.08 | 1.61272 / 58.72 | element 12 |
| 23 | -175.976 | 0.1 | air |  |
| 24 | infinity | 3 | air |  |
| 25 | 152.12 | 2.69 | 1.84666 / 23.78 | element 13 |
| 26 | -65.35 | 0.1 | air |  |
| 27 | -240.179 | 0.9 | 1.804 / 46.57 | element 14 |
| 28 | 29.838 | 5.04 | air |  |
| 29 | -26.216 | 0.8 | 1.618 / 63.33 | element 15 |
| 30 | 44.073 | 3.3 | air |  |
| 31 | 72.691 | 3.85 | 1.72342 / 37.95 | element 16 |
| 32 | -66.348 | 6.31 | air |  |
| 33 | 52 | 5.5 | 1.52249 / 59.84 | element 17 |
| 34 | -90.04 | 35.995576 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.32 | mm | 1.17 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 16, 20 of the patent change with the object distance. The patent prints
  these spaces for a close distance too, but not how far away the object is. The lens is given at
  infinity only.
