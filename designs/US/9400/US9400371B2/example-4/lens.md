# Telephoto lens, 16 elements, 294.28 mm, f/4.08

- lens: US9400371B2/example-4
- source: US9400371B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.28
- f_number: 4.08
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Image forming lens system and image pickup
apparatus using the same". It has 16 elements with spherical surfaces only. The focal length is
294.28 mm at f/4.08, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 0 | air |  |
| 3 | 130.284 | 9.05 | 1.497 / 81.54 | element 1 |
| 4 | -356.376 | 1 | air |  |
| 5 | 112.132 | 7 | 1.497 / 81.54 | element 2 |
| 6 | 2019.924 | 3.12 | air |  |
| 7 | -378.439 | 2.5 | 1.816 / 46.62 | element 3 |
| 8 | 443.781 | 3.16 | air |  |
| 9 | 84.662 | 8.81 | 1.497 / 81.54 | element 4 |
| 10 | -2126.642 | 2.26 | air |  |
| 11 | 464.562 | 2.08 | 1.72916 / 54.68 | element 5 |
| 12 | 135.009 | 17.92 | air |  |
| 13 | infinity | 0 | air |  |
| 14 | 72.538 | 2 | 1.72916 / 54.68 | element 6 |
| 15 | 36.937 | 7.8 | 1.43875 / 94.93 | element 7 |
| 16 | 201.138 | 1.44 | air |  |
| 17 | infinity | 2.5 | air |  |
| 18 | infinity | 16.52 | air |  |
| 19 | 669.312 | 2.46 | 1.84666 / 23.78 | element 8 |
| 20 | -146.217 | 1.09 | 1.816 / 46.62 | element 9 |
| 21 | 63.67 | 26.14 | air |  |
| 22 | infinity | 1.26 | air |  |
| 23 | 107.461 | 1 | 1.84666 / 23.88 | element 10 |
| 24 | 33.036 | 3.9 | 1.603 / 65.44 | element 11 |
| 25 | -103.883 | 6.71 | air |  |
| 26 | 121.257 | 4 | 1.80518 / 25.42 | element 12 |
| 27 | -39.538 | 1 | 1.755 / 52.32 | element 13 |
| 28 | 28.312 | 4.4 | air |  |
| 29 | -69.204 | 1 | 1.816 / 46.62 | element 14 |
| 30 | 84.343 | 3.5 | air |  |
| 31 | 81.637 | 2.68 | 1.62004 / 36.26 | element 15 |
| 32 | -88.059 | 1.77 | air |  |
| 33 | 57.133 | 2.75 | 1.54814 / 45.79 | element 16 |
| 34 | -255.125 | 47.850414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.28 | mm | 1.18 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 18, 21 of the patent change with the object distance. The patent prints
  these spaces for a close distance too, but not how far away the object is. The lens is given at
  infinity only.
