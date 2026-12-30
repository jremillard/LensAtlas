# Zoom lens, 10 elements, 28.81 to 67.2 mm, f/3.87 to 7.01

- lens: US5737129A/embodiment-2
- source: US5737129A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 67.2
- f_number: 3.87 to 7.01
- half_field_deg: 37.28 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 28.81 to 67.2 mm at f/3.87 to 7.01, with a half field
of 37.28 to 17.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 28.81 | 3.87 | 37.28 | 20.1561 | 18.429616 |
| 2 | 47.37 | 5.35 | 23.89 | 7.6496 | 29.620539 |
| 3 | 67.2 | 7.01 | 17.4 | 1.92 | 41.578459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.214 | 1.408 | 1.79668 / 45.37 | element 1 |
| 2 | 18.0261 | 3.456 | air |  |
| 3 | 44.7314 | 1.28 | 1.79668 / 45.37 | element 2 |
| 4 | 22.9482 | 2.304 | air |  |
| 5 | 21.1664 | 3.84027 | 1.7552 / 61 | element 3 |
| 6 | 50.1451 | d6 | air |  |
| 7 | 20.3433 | 2.56 | 1.62041 / 60.14 | element 4 |
| 8 | -331.3322 | 1.92 | air |  |
| 9 | 17.0517 | 3.444 | 1.56883 / 56.05 | element 5 |
| 10 | -20.4 | 1.024 | 1.86074 / 23.01 | element 6 |
| 11 | -199.8006 | 0.64 | air |  |
| 12 | -41.9971 | 2.822 | 1.81554 / 44.52 | element 7 |
| 13 | 18.4345 | 0.64 | air |  |
| 14 | 28.207 | 2.594 | 1.65128 / 38.18 | element 8 |
| 15 | -19.3152 | 0.64 | air |  |
| 16 | infinity | 4.48 | air | stop |
| 17 | -18.3092 | 2.304 | 1.7552 / 27.61 | element 9 |
| 18 | -15.2373 | 4.48 | air |  |
| 19 | -10.0186 | 1.536 | 1.79668 / 45.37 | element 10 |
| 20 | -26.791 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.4286 | mm | 0.0737 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 47.37 | mm | 0.189 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.6191 | mm | 0.118 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.2 | mm | 0.269 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.5765 | mm | 0.166 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
