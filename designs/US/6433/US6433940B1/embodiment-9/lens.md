# Zoom lens, 11 elements, 39.338 to 192.415 mm, f/4.79 to 13.9

- lens: US6433940B1/embodiment-9
- source: US6433940B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.338 to 192.415
- f_number: 4.79 to 13.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 11 elements
and 2 aspheric surfaces. The focal length is 39.338 to 192.415 mm at f/4.79 to 13.9. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.33845 | 4.79 | not given | 3.6 | 15.43402 | 6.02914 |
| 2 | 85.89193 | 8.07 | not given | 12.44329 | 7.47062 | 31.28139 |
| 3 | 192.41503 | 13.9 | not given | 20.17378 | 2.41555 | 83.65253 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.0753 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -59.5371 | 0.15 | air |  |
| 3 | 30.1811 | 3.7 | 1.497 / 81.54 | element 2 |
| 4 | -117.0178 | d4 | air |  |
| 5 | -22.3137 | 1.45 | 1.834 / 37.16 | element 3 |
| 6 | 13.4338 | 3.25 | 1.72825 / 28.46 | element 4 |
| 7 | -108.7335 | 0.15 | air |  |
| 8 | 33.7625 | 6.9858 | 1.80809 / 22.76 | element 5 |
| 9 | 21.1104 | 2.9 | 1.51742 / 52.43 | element 6 |
| 10 | -54.8767 | 0.15 | air |  |
| 11 | 39.6423 | 2.45 | 1.51633 / 64.14 | element 7 |
| 12 | -21.4789 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -33.482 | 0.15 | 1.52288 / 52.5 | element 8, asphere |
| 15 | -56.6945 | 1.45 | 1.801 / 34.97 | element 9 |
| 16 | 80.5137 | 0.29 | air |  |
| 17 | 40.996 | 3.1032 | 1.80518 / 25.42 | element 10 |
| 18 | -65.7107 | 4.8609 | air |  |
| 19 | -12.0731 | 1.68 | 1.7725 / 49.6 | element 11 |
| 20 | -84.4506 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.8485 | 7.4293E-06 | 1.2276E-07 | -1.941E-11 | -2.0467E-11 |
| 14 | -18.6612 | 3.1184E-06 | 5.1849E-07 | 3.1155E-09 | -7.6338E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33845 | mm | 0.157 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 85.89193 | mm | 0.344 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 192.41503 | mm | 0.77 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
