# Zoom lens, 7 elements, 39.2 to 101.7 mm, f/4.66 to 8.8

- lens: US5646787A/embodiment-1
- source: US5646787A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 101.7
- f_number: 4.66 to 8.8
- half_field_deg: 28.25 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 39.2 to 101.7 mm at f/4.66 to 8.8, with a half field of 28.25
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 |
|---|---|---|---|---|---|
| 1 | 39.2 | 4.66 | 28.25 | 16.1121 | 8.973136 |
| 2 | 63.1 | 6.4 | 18.95 | 7.7172 | 33.241238 |
| 3 | 101.7 | 8.8 | 12.05 | 2.5 | 72.45144 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.6407 | 2.3 | 1.51633 / 64.15 | element 1 |
| 2 | 31.5907 | 1.982 | air |  |
| 3 | -15.5977 | 1.4 | 1.79952 / 42.24 | element 2 |
| 4 | 66.4091 | 0.913 | air |  |
| 5 | -130.1853 | 3.576 | 1.51633 / 64.15 | element 3 |
| 6 | -13.7137 | 0.15 | air |  |
| 7 | 29.3015 | 3 | 1.56873 / 63.16 | element 4 |
| 8 | -34.774 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -100.0772 | 1.5 | 1.8044 / 39.58 | element 5, asphere |
| 11 | 50.0317 | 3.232 | 1.60342 / 38.01 | element 6 |
| 12 | -26.9662 | 3.709 | air | asphere |
| 13 | -10.9183 | 1.5 | 1.6968 / 55.52 | element 7 |
| 14 | -39.1314 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.0539E-05 | 1.3321E-07 | -3.494E-09 | 3.6384E-11 | 0 |
| 10 | -5.1349 | 4.2013E-05 | 6.2825E-07 | -7.7156E-09 | 1.2551E-10 | -5.864E-13 |
| 12 | 0 | 1.5851E-06 | 4.8733E-07 | -5.0359E-09 | 5.52E-11 | 4.0712E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.97 | mm | 0.0359 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.25 | mm | 0.133 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.7 | mm | 0.407 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.47 | mm | 0.29 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
