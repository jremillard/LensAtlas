# Zoom lens, 11 elements, 39.33 to 101.33 mm, f/3.9 to 8.1

- lens: US5166828A/embodiment-2
- source: US5166828A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 3.9 to 8.1
- half_field_deg: 28.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
one aspheric surface. The focal length is 39.33 to 101.33 mm at f/3.9 to 8.1, with a half field of
28.8 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 39.33 | 3.9 | 28.8 | 4.549 | 13.701 | 8.993732 |
| 2 | 63.13 | 5.6 | 18.9 | 11.86 | 6.39 | 27.163313 |
| 3 | 101.33 | 8.1 | 12.05 | 17.239 | 1.01 | 55.311626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.834 / 37.16 | element 1 |
| 2 | 37.788 | 1.87 | 1.56883 / 56.34 | element 2 |
| 3 | 229.215 | 0.2 | air |  |
| 4 | 24.798 | 2.59 | 1.58913 / 60.97 | element 3 |
| 5 | 714.876 | d5 | air |  |
| 6 | infinity | 2.2 | air | stop |
| 7 | -14.842 | 0.9 | 1.72916 / 54.68 | element 4 |
| 8 | -132.821 | 1.9 | air |  |
| 9 | 225.111 | 3.37 | 1.78472 / 25.68 | element 5 |
| 10 | -18.05 | 1.23 | air |  |
| 11 | infinity | 2.22 | 1.58913 / 60.97 | element 6 |
| 12 | -22.851 | 1 | air | asphere |
| 13 | -14.335 | 1.2 | 1.80518 / 25.43 | element 7 |
| 14 | 45.847 | 5.25 | 1.6968 / 55.52 | element 8 |
| 15 | -14.996 | d15 | air |  |
| 16 | -44.559 | 2.63 | 1.84666 / 23.78 | element 9 |
| 17 | -24.824 | 0.15 | air |  |
| 18 | -29.1 | 1.54 | 1.6968 / 55.52 | element 10 |
| 19 | 828.925 | 2.95 | air |  |
| 20 | -32.791 | 1.85 | 1.6968 / 55.52 | element 11 |
| 21 | 179.33 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 4.4262E-05 | 4.0304E-09 | 2.3743E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.99 | mm | 0.036 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.16 | mm | 0.109 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.31 | mm | 0.221 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
