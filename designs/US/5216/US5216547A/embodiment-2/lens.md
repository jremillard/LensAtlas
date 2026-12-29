# Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.3

- lens: US5216547A/embodiment-2
- source: US5216547A
- example: Embodiment 2, in text.md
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
| 1 | 36.22 | 4.7 | 30.8 | 3.476 | 9.904 | 9.830253 |
| 2 | 49.46 | 5.8 | 23.6 | 7.724 | 5.656 | 19.632633 |
| 3 | 67.55 | 7.3 | 17.75 | 11.235 | 2.145 | 32.642595 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.545 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 10.919 | 3.62 | 1.48749 / 70.2 | element 2 |
| 3 | 29.011 | d3 | air |  |
| 4 | infinity | 2.1 | air | stop |
| 5 | -8.861 | 1 | 1.7859 / 44.18 | element 3 |
| 6 | -16.977 | 0.8 | air |  |
| 7 | -28.675 | 1.8 | 1.51823 / 58.96 | element 4 |
| 8 | -11.268 | 0.2 | air |  |
| 9 | infinity | 2.3 | 1.58913 / 60.97 | element 5 |
| 10 | -16.007 | d10 | air | asphere |
| 11 | -49.794 | 1.4 | 1.62041 / 60.27 | element 6 |
| 12 | -70.759 | 3 | air |  |
| 13 | -16.161 | 1.7 | 1.56873 / 63.16 | element 7, asphere |
| 14 | 221.317 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.5274E-05 | -1.1449E-07 | 3.6893E-09 |
| 13 | 0 | 5.2742E-05 | 4.8466E-08 | 1.3957E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.83 | mm | 0.0393 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.46 | mm | 0.198 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.63 | mm | 0.0785 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.64 | mm | 0.131 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The angles of view are unreadable in text.md. They are taken from the page: 61.6, 47.2 and 35.5
  degrees, full angle.
