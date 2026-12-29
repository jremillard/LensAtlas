# Zoom lens, 12 elements, 6.055 to 61.215 mm, f/2.8 to 3.7

- lens: US6587281B2/embodiment-3
- source: US6587281B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.055 to 61.215
- f_number: 2.8 to 3.7
- half_field_deg: 29.7 to 3.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
12 elements and 2 aspheric surfaces. The focal length is 6.055 to 61.215 mm at f/2.8 to 3.7, with a
half field of 29.7 to 3.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.055 | 2.8 | 29.7 | 0.62 | 24.72 | 3.44 | 4.36 | 5.57 | 1.009213 |
| 2 | 16.902 | 3.26 | not given | 12.77 | 12.1 | 0.99 | 4.55 | 8.39 | 1.004828 |
| 3 | 61.215 | 3.7 | 3.07 | 23.21 | 2.29 | 0.94 | 9.57 | 2.77 | 1.004122 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.643 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 23.94 | 6 | 1.603 / 65.44 | element 2 |
| 3 | 119.124 | 0.1 | air |  |
| 4 | 28.996 | 3.5 | 1.72916 / 54.68 | element 3 |
| 5 | 79.387 | d5 | air |  |
| 6 | 35.735 | 1.2 | 1.83481 / 42.72 | element 4 |
| 7 | 7.639 | 5.89 | air |  |
| 8 | -22.117 | 0.9 | 1.51633 / 64.14 | element 5 |
| 9 | 10.853 | 3 | 1.84666 / 23.78 | element 6 |
| 10 | 37.122 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 12.107 | 2.5 | 1.56384 / 60.67 | element 7, asphere |
| 13 | -21.714 | 0.1 | air |  |
| 14 | 6.922 | 2.09 | 1.53996 / 59.46 | element 8 |
| 15 | 10.137 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 5.676 | d16 | air |  |
| 17 | -12.534 | 0.8 | 1.84666 / 23.78 | element 10 |
| 18 | 35.083 | 2.5 | 1.62588 / 35.7 | element 11 |
| 19 | -22.535 | 0.1 | air |  |
| 20 | 12.691 | 2.5 | 1.58913 / 61.25 | element 12 |
| 21 | -21.557 | d21 | air | asphere |
| 22 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 1.372 | -2.1721E-04 | -2.25003E-06 | 0 |
| 21 | -0.548 | 1.51758E-04 | 3.49481E-06 | -1.91684E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.055 | mm | 0.0242 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 16.902 | mm | 0.0676 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 61.215 | mm | 0.245 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
