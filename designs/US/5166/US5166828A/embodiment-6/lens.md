# Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.8 to 8.1

- lens: US5166828A/embodiment-6
- source: US5166828A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 3.8 to 8.1
- half_field_deg: 28.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
one aspheric surface. The focal length is 39.33 to 101.33 mm at f/3.8 to 8.1, with a half field of
28.8 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39.33 | 3.8 | 28.8 | 4.879 | 13.691 | 8.75286 |
| 2 | 63.13 | 5.5 | 18.9 | 11.448 | 7.122 | 26.806746 |
| 3 | 101.33 | 8.1 | 12.05 | 16.19 | 2.38 | 55.018408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.877 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 52.069 | 0.15 | air |  |
| 3 | 22.639 | 2.69 | 1.48749 / 70.2 | element 2 |
| 4 | 653.18 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -12.545 | 1.2 | 1.7725 / 49.66 | element 3 |
| 7 | 67.887 | 3.63 | 1.76182 / 26.55 | element 4 |
| 8 | -14.642 | 0.6 | air |  |
| 9 | 86.573 | 2.27 | 1.55963 / 61.17 | element 5 |
| 10 | -18.171 | 0.8 | air | asphere |
| 11 | -12.988 | 1.2 | 1.80518 / 25.43 | element 6 |
| 12 | 50.062 | 4.42 | 1.6968 / 55.52 | element 7 |
| 13 | -13.39 | d13 | air |  |
| 14 | -33.593 | 3.15 | 1.84666 / 23.78 | element 8 |
| 15 | -17.88 | 1.08 | air |  |
| 16 | -17.516 | 1.54 | 1.7725 / 49.66 | element 9 |
| 17 | -404.463 | 2.55 | air |  |
| 18 | -28.907 | 1.85 | 1.6968 / 55.52 | element 10 |
| 19 | -133.993 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.0691E-05 | -9.6184E-09 | 5.2437E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.81 | mm | 0.107 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.02 | mm | 0.22 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
