# Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.3

- lens: US5216547A/embodiment-1
- source: US5216547A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 67.55
- f_number: 4.7 to 7.3
- half_field_deg: 30.8 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit variable focal length
lens system". It has 7 elements and 2 aspheric surfaces. The focal length is 36.22 to 67.55 mm at
f/4.7 to 7.3, with a half field of 30.8 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 4.7 | 30.8 | 3.773 | 8.347 | 10.518717 |
| 2 | 49.46 | 5.8 | 23.6 | 7.585 | 4.536 | 20.165174 |
| 3 | 67.55 | 7.3 | 17.75 | 10.719 | 1.401 | 33.01157 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.948 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 10.48 | 3.5 | 1.48749 / 70.2 | element 2 |
| 3 | 27.442 | d3 | air |  |
| 4 | infinity | 2.1 | air | stop |
| 5 | -8.512 | 1 | 1.8061 / 40.95 | element 3 |
| 6 | -13.168 | 1.02 | air |  |
| 7 | -30.613 | 1.7 | 1.51602 / 56.8 | element 4 |
| 8 | -11.883 | 0.2 | air |  |
| 9 | -298.542 | 2.08 | 1.56873 / 63.16 | element 5 |
| 10 | -16.389 | d10 | air | asphere |
| 11 | -24.543 | 2.4 | 1.5005 / 56.68 | element 6 |
| 12 | -19.851 | 1.98 | air | asphere |
| 13 | -12.267 | 1.7 | 1.603 / 65.48 | element 7 |
| 14 | 622.82 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.3408E-05 | -5.9855E-07 | 1.029E-08 |
| 12 | 0 | -9.8303E-05 | 9.8303E-08 | -4.2943E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.52 | mm | 0.0421 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 49.46 | mm | 0.198 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.17 | mm | 0.0807 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.01 | mm | 0.132 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The angles of view are unreadable in text.md. They are taken from the page: 61.6, 47.2 and 35.5
  degrees, full angle.
