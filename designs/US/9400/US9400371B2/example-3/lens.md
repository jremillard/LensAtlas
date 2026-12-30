# Telephoto lens, 16 elements, 295.83 mm, f/4.09

- lens: US9400371B2/example-3
- source: US9400371B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295.83
- f_number: 4.09
- half_field_deg: 2.145
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Image forming lens system and image pickup
apparatus using the same". It has 16 elements with spherical surfaces only. The focal length is
295.83 mm at f/4.09, with a half field of 2.145 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.145 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.456 | 5.6 | 1.48749 / 70.23 | element 1 |
| 2 | -784.109 | 1 | air |  |
| 3 | 90 | 12.05 | 1.43875 / 94.93 | element 2 |
| 4 | -271.291 | 1 | air |  |
| 5 | -294.655 | 2 | 1.72916 / 54.68 | element 3 |
| 6 | 781.057 | 35.27 | air |  |
| 7 | infinity | 0 | air |  |
| 8 | 71.571 | 2 | 1.816 / 46.62 | element 4 |
| 9 | 45 | 8.13 | 1.43875 / 94.93 | element 5 |
| 10 | 198.96 | 1.44 | air |  |
| 11 | infinity | 2.5 | air |  |
| 12 | infinity | 26.61 | air |  |
| 13 | 231.285 | 2.3 | 1.92286 / 18.9 | element 6 |
| 14 | -914.014 | 0.9 | air |  |
| 15 | -411.494 | 1 | 1.883 / 40.76 | element 7 |
| 16 | 65.828 | 29.25 | air |  |
| 17 | 52.334 | 3 | 1.801 / 34.97 | element 8 |
| 18 | -592.949 | 2 | air |  |
| 19 | infinity | 1.85 | air |  |
| 20 | 1074.65 | 1 | 1.84666 / 23.78 | element 9 |
| 21 | 30.6 | 3.92 | 1.51633 / 64.14 | element 10 |
| 22 | 2693.557 | 10.92 | air |  |
| 23 | 325.054 | 3 | 1.80518 / 25.42 | element 11 |
| 24 | -43 | 1 | 1.603 / 65.44 | element 12 |
| 25 | 36.884 | 4.4 | air |  |
| 26 | -88.302 | 1.2 | 1.83481 / 42.71 | element 13 |
| 27 | 49.112 | 3.5 | air |  |
| 28 | 93.257 | 3.15 | 1.6393 / 44.87 | element 14 |
| 29 | -60.457 | 1.87 | air |  |
| 30 | 37.18 | 1.99 | 1.51823 / 58.9 | element 15 |
| 31 | 57 | 0 | air |  |
| 32 | 57 | 2 | 1.84666 / 23.78 | element 16 |
| 33 | 72 | 53.037414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295.83 | mm | 1.18 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 12, 16 of the patent change with the object distance. The patent prints
  these spaces for a close distance too, but not how far away the object is. The lens is given at
  infinity only.
