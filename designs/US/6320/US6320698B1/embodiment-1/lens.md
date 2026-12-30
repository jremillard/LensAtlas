# Zoom lens, 15 elements, 28.8 to 83.22 mm, f/3.52 to 4.51

- lens: US6320698B1/embodiment-1
- source: US6320698B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.8 to 83.22
- f_number: 3.52 to 4.51
- half_field_deg: 38.22 to 14.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with vibration reduction function". It
has 15 elements with spherical surfaces only. The focal length is 28.8 to 83.22 mm at f/3.52 to
4.51, with a half field of 38.22 to 14.12 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.52 | 38.22 | 41.76003 | 1.51227 | 20.48832 | 38.761149 |
| 2 | 83.22 | 4.51 | 14.12 | 1.28383 | 19.31217 | 2.68842 | 56.596779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.991 | 3 | 1.62041 / 60.35 | element 1 |
| 2 | 323.992 | 0.1 | air |  |
| 3 | 72.859 | 1.7 | 1.713 / 53.93 | element 2 |
| 4 | 25.449 | 8.1 | air |  |
| 5 | -579.75 | 1.2 | 1.77279 / 49.45 | element 3 |
| 6 | 34.197 | 3.5 | 1.80458 / 25.5 | element 4 |
| 7 | 59.886 | 0.1 | air |  |
| 8 | 33.227 | 2.4 | 1.86074 / 23.01 | element 5 |
| 9 | 43.3009 | d9 | air |  |
| 10 | 36.639 | 1.2 | 1.86074 / 23.01 | element 6 |
| 11 | 22.699 | 7.4 | 1.48749 / 70.41 | element 7 |
| 12 | -29.749 | 1.2 | 1.58144 / 40.76 | element 8 |
| 13 | -55.364 | 0.1 | air |  |
| 14 | 33.652 | 3.6 | 1.62041 / 60.35 | element 9 |
| 15 | -516.6524 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | -104.82 | 1.9 | 1.7847 / 26.05 | element 10 |
| 18 | -32.631 | 1 | 1.5168 / 64.1 | element 11 |
| 19 | 4434 | 1.2 | air |  |
| 20 | -52.62 | 1.2 | 1.56384 / 60.69 | element 12 |
| 21 | 37.001 | d21 | air |  |
| 22 | 319 | 5.5 | 1.58913 / 61.09 | element 13 |
| 23 | -29.749 | 0.1 | air |  |
| 24 | 92.773 | 3.7 | 1.61025 / 56.66 | element 14 |
| 25 | -76.518 | 2.8 | air |  |
| 26 | -29.81 | 1.2 | 1.79504 / 28.56 | element 15 |
| 27 | -155.945 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.761 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 83.22 | mm | 0.333 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.597 | mm | 0.226 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the second and the third lens group and says that it is best near
  the third group. Its place is not printed. It is taken 1.5 mm in front of the third group, and the
  picture hardly changes with it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
