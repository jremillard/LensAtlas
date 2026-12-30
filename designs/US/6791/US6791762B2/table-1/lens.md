# Zoom lens, 18 elements, 29 to 289.53 mm, f/3.5 to 6.5

- lens: US6791762B2/table-1
- source: US6791762B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 289.53
- f_number: 3.5 to 6.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "High zoom ratio lens". It has 18 elements and 3
aspheric surfaces. The focal length is 29 to 289.53 mm at f/3.5 to 6.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | not given | 1.698 | 20.845 | 6.685 | 40.055462 |
| 2 | 92.21 | 5.37 | not given | 32.301 | 10.646 | 2.574 | 71.203877 |
| 3 | 289.53 | 6.5 | not given | 57.566 | 0.991 | 1.117 | 89.648898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.94 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 80.58 | 6.5 | 1.497 / 81.6 | element 2 |
| 3 | -246.99 | 0.2 | air |  |
| 4 | 60.84 | 4 | 1.7725 / 49.6 | element 3 |
| 5 | 157.24 | d5 | air |  |
| 6 | 112.15 | 0.2 | 1.5361 / 41.2 | element 4, asphere |
| 7 | 68.35 | 0.8 | 1.83481 / 42.7 | element 5 |
| 8 | 15.9 | 5.8 | air |  |
| 9 | -31.95 | 0.8 | 1.6968 / 55.5 | element 6 |
| 10 | 89.3 | 0.1 | air |  |
| 11 | 32.92 | 4.8 | 1.84666 / 23.8 | element 7 |
| 12 | -32.92 | 0.8 | air |  |
| 13 | -22.39 | 0.9 | 1.83481 / 42.7 | element 8 |
| 14 | 475.95 | d14 | air |  |
| 15 | infinity | 0.9 | air | stop |
| 16 | 30.74 | 0.2 | 1.5361 / 41.2 | element 9, asphere |
| 17 | 30.74 | 4.1 | 1.618 / 63.4 | element 10 |
| 18 | 1234.19 | 0.1 | air |  |
| 19 | 29.65 | 3.9 | 1.497 / 81.6 | element 11 |
| 20 | -4488.15 | 0.9 | air |  |
| 21 | -100.35 | 0.8 | 1.84666 / 23.8 | element 12 |
| 22 | 128.33 | d22 | air |  |
| 23 | 19.39 | 6.2 | 1.48749 / 70.2 | element 13 |
| 24 | -104.58 | 0.2 | air |  |
| 25 | 71.24 | 0.8 | 1.7725 / 49.6 | element 14 |
| 26 | 16.56 | 0.8 | air |  |
| 27 | 20.87 | 5 | 1.51823 / 59 | element 15 |
| 28 | -68 | 0.2 | 1.5361 / 41.2 | element 16 |
| 29 | -68 | 0.2 | air | asphere |
| 30 | 66.3 | 7.2 | 1.54072 / 47.2 | element 17 |
| 31 | -11.31 | 0.8 | 1.7725 / 49.6 | element 18 |
| 32 | 101.58 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 33.6256 | 5.42142E-06 | 9.41353E-09 | -7.17372E-11 | 5.53524E-13 |
| 16 | -2.118 | -2.13533E-07 | 4.22277E-10 | 1.10635E-10 | -8.53798E-13 |
| 29 | 27.3693 | 1.56165E-05 | -5.46433E-09 | 2.26112E-10 | -7.28883E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 92.21 | mm | 0.369 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 289.53 | mm | 1.16 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
