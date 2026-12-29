# Zoom lens, 9 elements, 8.14 to 22.99 mm, f/2.8 to 5.2

- lens: US6333823B1/embodiment-4
- source: US6333823B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 22.99
- f_number: 2.8 to 5.2
- half_field_deg: 30 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 8.14 to 22.99 mm at f/2.8 to 5.2, with a half
field of 30 to 11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.14 | 2.8 | 30 | 2.145 | 21.025 | 10.69 | 9.737 | -0.001096 |
| 2 | 20.96 | 4.7 | 12.1 | 11.242 | 11.928 | 2.614 | 17.814 | -0.002847 |
| 3 | 22.99 | 5.2 | 11.1 | 11.046 | 12.124 | 0.887 | 19.54 | -0.002638 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.984 | 5.444 | 1.48749 / 70.2 | element 1 |
| 2 | 158.247 | d2 | air |  |
| 3 | 24.611 | 1.4 | 1.834 / 37.2 | element 2 |
| 4 | 7.416 | 4.41 | air |  |
| 5 | -22.119 | 1.3 | 1.6968 / 55.5 | element 3 |
| 6 | 25.415 | 1.221 | air |  |
| 7 | 18.05 | 2.619 | 1.80518 / 25.4 | element 4 |
| 8 | -273.62 | d8 | air |  |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | 14.806 | 2.6 | 1.6691 / 55.4 | 9 in the patent, element 5, asphere |
| 11 | -42.91 | 0.1 | air | 10 in the patent |
| 12 | 7.828 | 2.7 | 1.48749 / 70.2 | 11 in the patent, element 6 |
| 13 | 47.357 | 0.036 | air | 12 in the patent |
| 14 | 22.821 | 1.2 | 1.84666 / 23.8 | 13 in the patent, element 7 |
| 15 | 7.174 | 2.173 | air | 14 in the patent |
| 16 | 11.058 | 2.2 | 1.6691 / 55.4 | 15 in the patent, element 8, asphere |
| 17 | 7.547 | d17 | air | 16 in the patent |
| 18 | 57.793 | 2.2 | 1.80518 / 25.4 | 17 in the patent, element 9 |
| 19 | -20.11 | 1.9 | air | 18 in the patent |
| 20 | infinity | 1.4 | 1.51633 / 64.1 | 19 in the patent |
| 21 | infinity | d21 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -1 | -1.42E-05 | 7.928E-09 | -1.696E-09 |
| 16 | -1 | -1.255E-04 | -4.355E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 20.96 | mm | 0.0838 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 22.99 | mm | 0.092 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
