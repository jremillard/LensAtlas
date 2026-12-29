# Zoom lens, 11 elements, 39 to 107 mm, f/4.2 to 8

- lens: US5493447A/embodiment-4
- source: US5493447A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 107
- f_number: 4.2 to 8
- half_field_deg: 28.6 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Small-sized zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 39 to 107 mm at f/4.2 to 8, with a half field of 28.6
to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.2 | 28.6 | 2.8298 | 4.3083 | 13.3722 | 7.181714 |
| 2 | 69.7 | 6 | 16.8 | 12.3374 | 2.5194 | 5.6535 | 25.747679 |
| 3 | 107 | 8 | 11.2 | 18.1772 | 1.1457 | 1.1874 | 46.89358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.663 | 1.3 | 1.80518 / 25.35 | element 1 |
| 2 | 39.6248 | 3 | 1.58913 / 61.09 | element 2 |
| 3 | 787.3008 | 0.1 | air |  |
| 4 | 20.0533 | 2 | 1.62041 / 60.14 | element 3 |
| 5 | 30.9558 | d5 | air |  |
| 6 | -20.8912 | 1 | 1.79668 / 45.37 | element 4 |
| 7 | 23.6806 | 2.5 | 1.79504 / 28.56 | element 5 |
| 8 | -55.9696 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 218.54 | 2 | 1.62041 / 60.14 | element 6 |
| 11 | -32.7974 | 0.1 | air |  |
| 12 | 73.4875 | 3 | 1.5186 / 69.98 | element 7 |
| 13 | -11.6767 | 1 | 1.78472 / 25.8 | element 8 |
| 14 | -20.478 | d14 | air |  |
| 15 | -33.0645 | 2.5 | 1.78472 / 25.8 | element 9 |
| 16 | -17.6209 | 1 | air |  |
| 17 | -19.1448 | 1.3 | 1.713 / 53.93 | element 10 |
| 18 | -164.5709 | 4.4 | air |  |
| 19 | -16.2067 | 1.2 | 1.713 / 53.93 | element 11 |
| 20 | -51.9683 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.1819 | mm | 0.0287 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 69.7 | mm | 0.279 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.7482 | mm | 0.103 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.895 | mm | 0.188 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
