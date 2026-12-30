# Zoom lens, 19 elements, 81.6 to 392 mm, f/4.59 to 5.77

- lens: US9091841B2/example-2
- source: US9091841B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: 4.59 to 5.77
- half_field_deg: 14.8 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus having
the zooming optical system, and method for manufacturing zooming optical system". It has 19 elements
with spherical surfaces only. The focal length is 81.6 to 392 mm at f/4.59 to 5.77, with a half
field of 14.8 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d22 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.59 | 14.8 | 6.027 | 38.421 | 9.884 | 39.081 | 17.135 | 64.549685 |
| 2 | 240 | 4.96 | 5 | 41.419 | 16.139 | 18.1 | 10.416 | 17.511 | 71.51425 |
| 3 | 392 | 5.77 | 3.05 | 47.116 | 2 | 16.2 | 2 | 17.879 | 89.909706 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 335.544 | 2.5 | 1.85026 / 32.35 | element 1 |
| 2 | 93.505 | 7.996 | 1.49782 / 82.51 | element 2 |
| 3 | -1086.225 | 0.1 | air |  |
| 4 | 96.595 | 7.149 | 1.49782 / 82.51 | element 3 |
| 5 | 2728.493 | 0.1 | air |  |
| 6 | 88.859 | 7.036 | 1.49782 / 82.51 | element 4 |
| 7 | 1101.814 | d7 | air |  |
| 8 | 1028.718 | 3.605 | 1.84666 / 23.78 | element 5 |
| 9 | -72.545 | 2 | 1.618 / 63.37 | element 6 |
| 10 | 54.82 | 2.862 | air |  |
| 11 | -227.525 | 2 | 1.72916 / 54.66 | element 7 |
| 12 | 40.357 | 3.253 | 1.80809 / 22.79 | element 8 |
| 13 | 150.185 | 2.893 | air |  |
| 14 | -53.892 | 2 | 1.83481 / 42.72 | element 9 |
| 15 | 136.842 | d15 | air |  |
| 16 | 141.465 | 4.145 | 1.72916 / 54.66 | element 10 |
| 17 | -67.855 | 0.2 | air |  |
| 18 | 128.206 | 4.357 | 1.49782 / 82.51 | element 11 |
| 19 | -60.471 | 2 | 2.00069 / 25.45 | element 12 |
| 20 | -168.761 | d20 | air |  |
| 21 | -75.436 | 2 | 1.72916 / 54.66 | element 13 |
| 22 | -170.623 | d22 | air |  |
| 23 | infinity | 2 | air | stop |
| 24 | 39.72 | 3.23 | 1.49782 / 82.51 | element 14 |
| 25 | 107.621 | 4.538 | air |  |
| 26 | 84.859 | 4.75 | 1.51742 / 52.3 | element 15 |
| 27 | -54.303 | 2 | 1.72825 / 28.46 | element 16 |
| 28 | -156.848 | d28 | air |  |
| 29 | 125.494 | 2 | 1.816 / 46.62 | element 17 |
| 30 | 20.977 | 4.948 | 1.62004 / 36.3 | element 18 |
| 31 | -39.213 | 2.487 | air |  |
| 32 | -30.042 | 2 | 1.883 / 40.76 | element 19 |
| 33 | -376.111 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 64.6 | mm | 0.258 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 240 | mm | 0.96 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.5 | mm | 0.286 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.9 | mm | 0.36 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
