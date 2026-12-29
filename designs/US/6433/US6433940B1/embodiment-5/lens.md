# Zoom lens, 11 elements, 39.299 to 174.702 mm, f/4.97 to 13.69

- lens: US6433940B1/embodiment-5
- source: US6433940B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.299 to 174.702
- f_number: 4.97 to 13.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 11 elements
and 2 aspheric surfaces. The focal length is 39.299 to 174.702 mm at f/4.97 to 13.69. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.29851 | 4.97 | not given | 3.6983 | 12.35587 | 8.27239 |
| 2 | 80.05797 | 7.8 | not given | 12.5703 | 5.79424 | 30.81038 |
| 3 | 174.70221 | 13.69 | not given | 20.386 | 1.0058 | 77.78114 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.1261 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -54.4475 | 0.2 | air |  |
| 3 | 25.5172 | 2.45 | 1.497 / 81.54 | element 2 |
| 4 | -133.2284 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -16.9532 | 1 | 1.7725 / 49.6 | element 3 |
| 7 | 8.7541 | 3.35 | 1.69895 / 30.13 | element 4 |
| 8 | -73.0913 | 0.2 | air |  |
| 9 | 28.8312 | 3.12 | 1.58913 / 61.28 | element 5 |
| 10 | -19.3441 | 0.71 | air | asphere |
| 11 | -26.5172 | 1 | 1.80518 / 25.42 | element 6 |
| 12 | 26.5172 | 3.63 | 1.6968 / 55.53 | element 7 |
| 13 | -14.7051 | d13 | air |  |
| 14 | -38.0113 | 0.25 | 1.50573 / 56.19 | element 8, asphere |
| 15 | -47.4953 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | 47.4953 | 0.1 | air |  |
| 17 | 33.393 | 3.56 | 1.80518 / 25.42 | element 10 |
| 18 | -194.3824 | 4.56 | air |  |
| 19 | -14.6522 | 1.5 | 1.6968 / 55.53 | element 11 |
| 20 | -493.1845 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.0859 | 7.1654E-05 | 2.9034E-07 | 2.2409E-09 | -1.9366E-10 |
| 14 | -3.2629 | 3.8379E-05 | 7.9877E-08 | -1.1213E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.29851 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 80.05797 | mm | 0.32 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 174.70221 | mm | 0.699 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
