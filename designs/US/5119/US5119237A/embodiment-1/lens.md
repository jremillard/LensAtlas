# Zoom lens, 10 elements, 9.27 to 52.38 mm, f/1.6 to 2.99

- lens: US5119237A/embodiment-1
- source: US5119237A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 52.38
- f_number: 1.6 to 2.99
- half_field_deg: 24.4 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
2 aspheric surfaces. The focal length is 9.27 to 52.38 mm at f/1.6 to 2.99, with a half field of
24.4 to 4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d15 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 1.6 | 24.4 | 1 | 17.288 | 14.721 | 6.989 | 1.32825 |
| 2 | 22.035 | not given | not given | 12.572 | 5.716 | 10.956 | 10.754 | 1.328074 |
| 3 | 52.38 | 2.99 | 4.6 | 17.288 | 1 | 1.8 | 19.91 | 1.328138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.2029 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 20.7986 | 0.12 | air |  |
| 3 | 21.2435 | 6 | 1.713 / 53.84 | element 2 |
| 4 | -221.6437 | d4 | air |  |
| 5 | 76.6514 | 0.9 | 1.72 / 50.25 | element 3 |
| 6 | 12.9184 | 3.3 | air |  |
| 7 | -15.3139 | 0.8 | 1.56873 / 63.16 | element 4 |
| 8 | 19.6755 | 2.5 | 1.84666 / 23.78 | element 5 |
| 9 | 109.6155 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 27.0683 | 2.6 | 1.6968 / 55.52 | element 6 |
| 12 | -1184.3507 | 0.2 | air | asphere |
| 13 | 26.1745 | 1 | 1.80518 / 25.43 | element 7 |
| 14 | 15.6653 | 7 | 1.60311 / 60.7 | element 8 |
| 15 | -30.7946 | d15 | air | asphere |
| 16 | 37.3383 | 1 | 1.80518 / 25.43 | element 9 |
| 17 | 10.6186 | 1.6 | air |  |
| 18 | 22.8778 | 3.5 | 1.6968 / 55.52 | element 10 |
| 19 | -27.9936 | 2.9 | air |  |
| 20 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 21 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 22 | infinity | 2.6 | air |  |
| 23 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 5.1861E-06 | 5.4698E-07 | -1.8471E-09 |
| 15 | 0 | 4.221E-05 | -7.4263E-07 | 2.978E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22.035 | mm | 0.0881 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 52.38 | mm | 0.21 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
