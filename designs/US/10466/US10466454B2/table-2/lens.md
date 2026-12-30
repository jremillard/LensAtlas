# Zoom lens, 12 elements, 18.5 to 53.5 mm, f/3.61 to 5.74

- lens: US10466454B2/table-2
- source: US10466454B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.61 to 5.74
- half_field_deg: 38.47 to 14.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, imaging device and method for
manufacturing the zoom optical system". It has 12 elements with spherical surfaces only. The focal
length is 18.5 to 53.5 mm at f/3.61 to 5.74, with a half field of 38.47 to 14.32 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d23 |
|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.606 | 38.474 | 1.003 | 12.973 | 17.339834 |
| 2 | 34.176 | 4.649 | 21.695 | 12.242 | 5.166 | 26.468904 |
| 3 | 53.5 | 5.743 | 14.318 | 19.287 | 1 | 36.022075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.608 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 33.721 | 6.519 | 1.59319 / 67.9 | element 2 |
| 3 | 45648.551 | d3 | air |  |
| 4 | 45.31 | 1.5 | 1.85026 / 32.35 | element 3 |
| 5 | 11.154 | 5.514 | air |  |
| 6 | -66.392 | 1 | 1.83481 / 42.73 | element 4 |
| 7 | 28.177 | 0.2 | air |  |
| 8 | 19.025 | 4.19 | 1.84666 / 23.8 | element 5 |
| 9 | -36.189 | 0.897 | air |  |
| 10 | -20.633 | 1 | 1.83481 / 42.73 | element 6 |
| 11 | -125.484 | d11 | air |  |
| 12 | -244.725 | 1.512 | 1.83481 / 42.73 | element 7 |
| 13 | -35.967 | 3.717 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 11.692 | 7.246 | 1.49782 / 82.57 | element 8 |
| 16 | -15.635 | 0.8 | 1.84666 / 23.8 | element 9 |
| 17 | -55.007 | 2.028 | air |  |
| 18 | 119.072 | 0.8 | 1.6968 / 55.52 | element 10 |
| 19 | 30.792 | 1.886 | air |  |
| 20 | 46.232 | 7.366 | 1.801 / 34.92 | element 11 |
| 21 | -29.295 | 2.129 | air |  |
| 22 | -9.299 | 1 | 1.90265 / 35.72 | element 12 |
| 23 | -17.109 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.33 | mm | 0.0693 | printed | lens table of Table 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.474 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 34.176 | mm | 0.137 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.452 | mm | 0.106 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.995 | mm | 0.144 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
