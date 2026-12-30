# Zoom lens, 13 elements, 3.605 to 101.927 mm, f/1.47 to 3.8

- lens: US9557541B2/embodiment-4
- source: US9557541B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.605 to 101.927
- f_number: 1.47 to 3.8
- half_field_deg: 34.2 to 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system and photographing
apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 3.605 to 101.927 mm at
f/1.47 to 3.8, with a half field of 34.2 to 1.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.175 behind surface 15, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 3.605 | 1.47 | 34.2 | 0.65 | 28.454 | 9.434 | 5.42 |
| 2 | 37.87 | 3.08 | 3.7 | 23.034 | 6.07 | 3.216 | 11.638 |
| 3 | 101.927 | 3.8 | 1.38 | 27.182 | 1.923 | 11.927 | 2.927 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.456 | 1.4 | 1.8 / 29.84 | element 1 |
| 2 | 34.99 | 7.27 | 1.497 / 81.61 | element 2 |
| 3 | -688.313 | 0.2 | air |  |
| 4 | 38.585 | 4.5 | 1.497 / 81.61 | element 3 |
| 5 | 229.88 | 0.15 | air |  |
| 6 | 30.028 | 3.5 | 1.6968 / 55.46 | element 4 |
| 7 | 82.507 | d7 | air |  |
| 8 | 57.351 | 0.8 | 1.883 / 40.81 | element 5 |
| 9 | 6.026 | 3.711 | air |  |
| 10 | -15.163 | 0.6 | 1.883 / 40.81 | element 6 |
| 11 | 62.603 | 0.15 | air |  |
| 12 | 15.23 | 3.52 | 1.84666 / 23.78 | element 7 |
| 13 | -15.23 | 0.6 | 1.7725 / 49.62 | element 8 |
| 14 | 40.337 | d14 | air |  |
| 15 | 15 | 0.35 | air |  |
| 16 | 11.975 | 3.79 | 1.68997 / 53 | element 9, asphere |
| 17 | -88.107 | 0.15 | air |  |
| 18 | 14.11 | 1.83 | 1.58913 / 61.25 | element 10 |
| 19 | 34.296 | 0.88 | 1.8 / 29.84 | element 11 |
| 20 | 8.931 | d20 | air |  |
| 21 | 13.882 | 4.2 | 1.58913 / 61 | element 12, asphere |
| 22 | -8.093 | 1.22 | 1.84666 / 23.78 | element 13 |
| 23 | -14.623 | d23 | air |  |
| 24 | infinity | 2.41 | 1.51633 / 64.14 |  |
| 25 | infinity | 2.811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -8.48E-05 | -8.63E-08 | -3.89E-09 | 7.69E-12 |
| 21 | 0 | -6.72E-05 | -1.2E-06 | 1.2E-07 | -2.86E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.605 | mm | 0.0144 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.79 | mm | 0.0392 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 37.87 | mm | 0.151 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.927 | mm | 0.408 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
