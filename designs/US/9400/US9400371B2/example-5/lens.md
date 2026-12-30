# Telephoto lens, 14 elements, 296.99 mm

- lens: US9400371B2/example-5
- source: US9400371B2
- example: Example 5, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 296.99
- f_number: not given
- half_field_deg: 2.135
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Image forming lens system and image pickup
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
296.99 mm, with a half field of 2.135 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 2.135 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.069 | 7.25 | 1.48749 / 70.23 | element 1 |
| 2 | -1234.289 | 21.66 | air |  |
| 3 | 81.413 | 12.5 | 1.43875 / 94.93 | element 2 |
| 4 | -204.639 | 0.5 | air |  |
| 5 | -235.149 | 2 | 1.7859 / 44.2 | element 3 |
| 6 | 833.104 | 27.88 | air |  |
| 7 | 61.034 | 2 | 1.71999 / 50.23 | element 4 |
| 8 | 35.478 | 8.53 | 1.43875 / 94.93 | element 5 |
| 9 | 205.759 | 10 | air |  |
| 10 | infinity | 6 | air |  |
| 11 | 343.549 | 3 | 1.92286 / 18.9 | element 6 |
| 12 | -135.982 | 0.5 | air |  |
| 13 | -106.323 | 1.1 | 1.69895 / 30.13 | element 7 |
| 14 | 56.725 | 29.21 | air |  |
| 15 | infinity | 1 | air |  |
| 16 | 81.892 | 1 | 1.85026 / 32.27 | element 8 |
| 17 | 33.821 | 4.29 | 1.48749 / 70.23 | element 9 |
| 18 | -74.649 | 2.25 | air |  |
| 19 | -88.206 | 1 | 1.497 / 81.54 | element 10 |
| 20 | 110.546 | 2.3 | air |  |
| 21 | -107.075 | 2.6 | 1.84666 / 23.78 | element 11 |
| 22 | -38.63 | 3 | air |  |
| 23 | -43.284 | 1.5 | 1.7725 / 49.6 | element 12 |
| 24 | 48.41 | 5 | air |  |
| 25 | 53.727 | 1 | 1.84666 / 23.78 | element 13 |
| 26 | 33.3 | 7 | 1.72047 / 34.71 | element 14 |
| 27 | -105.115 | 65.311238 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 296.99 | mm | 1.19 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 10, 14 of the patent change with the object distance. The patent prints
  these spaces for a close distance too, but not how far away the object is. The lens is given at
  infinity only.
- F-number: the patent prints 36.49, surely a misprint. The other examples have 4.05 to 4.09.
