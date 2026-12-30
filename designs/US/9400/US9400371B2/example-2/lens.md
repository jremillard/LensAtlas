# Telephoto lens, 17 elements, 291.95 mm, f/4.05

- lens: US9400371B2/example-2
- source: US9400371B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291.95
- f_number: 4.05
- half_field_deg: 2.18
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Image forming lens system and image pickup
apparatus using the same". It has 17 elements with spherical surfaces only. The focal length is
291.95 mm at f/4.05, with a half field of 2.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.18 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.243 | 5.2 | 1.48749 / 70.23 | element 1 |
| 2 | 1167.575 | 1 | air |  |
| 3 | 70.8 | 12.4 | 1.43875 / 94.93 | element 2 |
| 4 | -1405.411 | 2 | 1.691 / 54.82 | element 3 |
| 5 | 388.125 | 28.63 | air |  |
| 6 | 70.749 | 2 | 1.788 / 47.37 | element 4 |
| 7 | 39.267 | 11 | 1.43875 / 94.93 | element 5 |
| 8 | 412.816 | 0 | air |  |
| 9 | infinity | 5.01 | air |  |
| 10 | 115.99 | 6.1 | 1.60342 / 38.03 | element 6 |
| 11 | -153.511 | 1.5 | 1.83481 / 42.71 | element 7 |
| 12 | 146.105 | 21.14 | air |  |
| 13 | 807.147 | 1.8 | 1.78472 / 25.68 | element 8 |
| 14 | -307.862 | 1 | 1.64 / 60.08 | element 9 |
| 15 | 53.77 | 29.86 | air |  |
| 16 | 72.543 | 2.8 | 1.84666 / 23.78 | element 10 |
| 17 | 150 | 2.4 | air |  |
| 18 | infinity | 1.8 | air |  |
| 19 | 66.61 | 1 | 1.84666 / 23.78 | element 11 |
| 20 | 28.5 | 4.24 | 1.51633 / 64.14 | element 12 |
| 21 | -237.459 | 15.51 | air |  |
| 22 | 126.318 | 3 | 1.80518 / 25.42 | element 13 |
| 23 | -65.633 | 1 | 1.603 / 65.44 | element 14 |
| 24 | 24 | 3.25 | air |  |
| 25 | -44.111 | 1.2 | 1.79952 / 42.22 | element 15 |
| 26 | 197.168 | 3.5 | air |  |
| 27 | 57.692 | 3.9 | 1.651 / 56.16 | element 16 |
| 28 | -56.296 | 10.54 | air |  |
| 29 | infinity | 2 | air |  |
| 30 | 140.002 | 3 | 1.6727 / 32.1 | element 17 |
| 31 | 600.028 | 40.780855 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291.95 | mm | 1.17 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 12, 15 of the patent change with the object distance. The patent prints
  these spaces for a close distance too, but not how far away the object is. The lens is given at
  infinity only.
