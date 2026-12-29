# Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.1

- lens: US5216547A/embodiment-5
- source: US5216547A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 67.55
- f_number: 4.7 to 7.1
- half_field_deg: 30.8 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit variable focal length
lens system". It has 7 elements and 2 aspheric surfaces. The focal length is 36.22 to 67.55 mm at
f/4.7 to 7.1, with a half field of 30.8 to 17.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 4.7 | 30.8 | 3.467 | 9.543 | 10.347861 |
| 2 | 49.46 | 5.8 | 23.6 | 7.609 | 5.401 | 20.096553 |
| 3 | 67.55 | 7.1 | 17.75 | 11.065 | 1.945 | 32.980904 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.805 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 10.18 | 0.5 | air |  |
| 3 | 10.15 | 3.62 | 1.48749 / 70.2 | element 2 |
| 4 | 28.638 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -8.094 | 1 | 1.7859 / 44.18 | element 3 |
| 7 | -10.815 | 1.12 | air |  |
| 8 | -25.05 | 1.6 | 1.48749 / 70.2 | element 4 |
| 9 | -12.081 | 0.2 | air |  |
| 10 | -93.749 | 2.21 | 1.50137 / 56.4 | element 5 |
| 11 | -14.745 | d11 | air | asphere |
| 12 | -17.691 | 1.4 | 1.48749 / 70.2 | element 6 |
| 13 | -22.027 | 1.34 | air |  |
| 14 | -15.635 | 1.7 | 1.51633 / 64.15 | element 7, asphere |
| 15 | 131.887 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 9.3664E-05 | -5.1245E-07 | 1.2176E-08 |
| 14 | 0 | 9.0205E-05 | 1.7243E-08 | 3.6974E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.35 | mm | 0.0414 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 49.46 | mm | 0.198 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.1 | mm | 0.0804 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.98 | mm | 0.132 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The angles of view are unreadable in text.md. They are taken from the page: 61.6, 47.2 and 35.5
  degrees, full angle.
