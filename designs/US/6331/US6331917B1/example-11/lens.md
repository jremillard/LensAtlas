# Zoom lens, 9 elements, 5.504 to 15.856 mm, f/1.99 to 2.71

- lens: US6331917B1/example-11
- source: US6331917B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.504 to 15.856
- f_number: 1.99 to 2.71
- half_field_deg: 34.15 to 12.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 5.504 to 15.856 mm at f/1.99 to 2.71, with a half field of
34.15 to 12.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.504 | 1.99 | 34.15 | 0.7566 | 8.7125 | 4.9718 | 2.2537 | 5.468131 |
| 2 | 9.432 | 2.27 | not given | 5.0506 | 4.4098 | 3.2094 | 3.0666 | 6.417372 |
| 3 | 15.856 | 2.711 | 12.27 | 8.197 | 1.3 | 0.936 | 3.9604 | 7.79278 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2001 | 1.173 | 1.80518 / 25.42 | element 1 |
| 2 | 13.0296 | 0.3357 | air |  |
| 3 | 13.9728 | 4.847 | 1.6968 / 55.53 | element 2 |
| 4 | 3102.7527 | d4 | air |  |
| 5 | 424.607 | 0.8 | 1.7725 / 49.6 | element 3 |
| 6 | 5.6105 | 2.9586 | air |  |
| 7 | -105.0017 | 0.8 | 1.48749 / 70.23 | element 4 |
| 8 | 10.6618 | 2.3225 | 1.7225 / 29.2 | element 5 |
| 9 | 74.1193 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 9.2181 | 2.9948 | 1.6691 / 55.4 | element 6, asphere |
| 12 | -30.4447 | 0.1424 | air |  |
| 13 | 7.5345 | 2.5546 | 1.6779 / 55.34 | element 7 |
| 14 | 80.3022 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 4.9693 | d15 | air |  |
| 16 | 9.4973 | 2.8365 | 1.6691 / 55.4 | element 9, asphere |
| 17 | -38.4689 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.6558E-04 | 4.2392E-06 | -5.4464E-07 | 1.2756E-08 |
| 11 | -0.2184 | -1.8121E-04 | -1.3295E-06 | 1.4549E-07 | -4.6461E-09 |
| 16 | 0 | -2.5114E-04 | 3.1103E-06 | -1.1345E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.504 | mm | 0.022 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 9.432 | mm | 0.0377 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 15.856 | mm | 0.0634 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
