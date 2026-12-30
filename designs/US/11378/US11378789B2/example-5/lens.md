# Zoom lens, 20 elements, 72 to 194 mm, f/2.9

- lens: US11378789B2/example-5
- source: US11378789B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 2.9
- half_field_deg: 16.78 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus,
and method for producing variable power optical system". It has 20 elements with spherical surfaces
only. The focal length is 72 to 194 mm at f/2.9, with a half field of 16.78 to 6.17 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d27 | d32 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 2.9 | 16.78 | 4.814 | 47.355 | 3.926 | 12.456 | 56.927134 |
| 2 | 135 | 2.9 | 8.855 | 35.125 | 17.044 | 5.676 | 10.707 | 56.92344 |
| 3 | 194 | 2.9 | 6.17 | 50.498 | 1.672 | 3.926 | 12.456 | 56.924155 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.529 | 2 | 2.001 / 29.12 | element 1 |
| 2 | 87.331 | 8.531 | 1.49782 / 82.57 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 98.713 | 7.17 | 1.59319 / 67.9 | element 3 |
| 5 | 4788.062 | d5 | air |  |
| 6 | 47.272 | 1.8 | 1.816 / 46.59 | element 4 |
| 7 | 28.661 | 7.698 | air |  |
| 8 | -127.65 | 1.5 | 1.59319 / 67.9 | element 5 |
| 9 | 81.617 | 0.1 | air |  |
| 10 | 43.647 | 4.153 | 1.84666 / 23.78 | element 6 |
| 11 | 112.228 | 4.379 | air |  |
| 12 | -60.267 | 1.5 | 1.59319 / 67.9 | element 7 |
| 13 | 996.568 | d13 | air |  |
| 14 | infinity | 1.7 | air | stop |
| 15 | 1313.986 | 3.652 | 1.83481 / 42.73 | element 8 |
| 16 | -99.184 | 0.1 | air |  |
| 17 | 52.552 | 6.119 | 1.49782 / 82.57 | element 9 |
| 18 | -205.871 | 2 | air |  |
| 19 | -66.093 | 1.8 | 1.85026 / 32.35 | element 10 |
| 20 | 322.065 | 20.079 | air |  |
| 21 | -1005.585 | 4.958 | 1.83481 / 42.73 | element 11 |
| 22 | -58.031 | 0.2 | air |  |
| 23 | 69.847 | 7.276 | 1.59319 / 67.9 | element 12 |
| 24 | -54.714 | 1.8 | 2.001 / 29.12 | element 13 |
| 25 | -1246.69 | 0.1 | air |  |
| 26 | 60.822 | 3.713 | 1.59319 / 67.9 | element 14 |
| 27 | 401.969 | d27 | air |  |
| 28 | 5863.376 | 1.2 | 1.72825 / 28.38 | element 15 |
| 29 | 45.703 | 1.11 | air |  |
| 30 | 85.476 | 5.129 | 1.84666 / 23.78 | element 16 |
| 31 | -39.17 | 1.2 | 1.72916 / 54.61 | element 17 |
| 32 | 34.852 | d32 | air |  |
| 33 | 527.827 | 1.8 | 1.83481 / 42.73 | element 18 |
| 34 | 71.283 | 1.618 | air |  |
| 35 | 53.168 | 7.555 | 1.83481 / 42.73 | element 19 |
| 36 | -39.888 | 1.8 | 2.00069 / 25.46 | element 20 |
| 37 | -208.656 | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56.9 | mm | 0.228 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.9 | mm | 0.228 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.9 | mm | 0.228 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
