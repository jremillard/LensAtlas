# Zoom lens, 12 elements, 9.111 to 71.784 mm, f/2

- lens: US5870231A/embodiment-1
- source: US5870231A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.111 to 71.784
- f_number: 2
- half_field_deg: 25.02 to 3
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 9.111 to 71.784 mm at f/2, with a half field of 25.02
to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.1114 | 2 | 25.025 | 1.5 | 38.8934 | 6.3241 | 4.481855 |
| 2 | 25.4599 | 2 | 9.145 | 23.9493 | 16.4476 | 1.5942 | 9.210313 |
| 3 | 71.7835 | 2 | 3 | 38.8934 | 1.5 | 2.5239 | 8.283022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.7539 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 45.5015 | 6.7348 | 1.57098 / 71.3 | element 2 |
| 3 | 5906.5945 | 0.1 | air |  |
| 4 | 37.5124 | 4.7882 | 1.57098 / 71.3 | element 3 |
| 5 | 85.2972 | d5 | air |  |
| 6 | 92.0724 | 1.2 | 1.60548 / 60.7 | element 4 |
| 7 | 10.8422 | 6.7907 | air |  |
| 8 | -22.5869 | 1.2 | 1.60548 / 60.7 | element 5 |
| 9 | 43.6931 | 0.15 | air |  |
| 10 | 24.6146 | 5 | 1.84281 / 21 | element 6 |
| 11 | 85.1768 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 121.6395 | 2.5 | 1.6052 / 65.48 | element 7 |
| 14 | -40.0294 | 0.15 | air |  |
| 15 | 19.911 | 6.5 | 1.6052 / 65.48 | element 8 |
| 16 | -249.2357 | 2.577 | air |  |
| 17 | -42.627 | 1 | 1.85504 / 23.78 | element 9 |
| 18 | 75.3501 | d18 | air |  |
| 19 | 35.5656 | 6.5006 | 1.67158 / 33.04 | element 10 |
| 20 | 16.8551 | 1.3634 | air |  |
| 21 | 45.5948 | 2.5 | 1.6052 / 65.48 | element 11 |
| 22 | -34.5358 | 0.8734 | air |  |
| 23 | 15.7466 | 6.5 | 1.6052 / 65.48 | element 12 |
| 24 | 44.1299 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1114 | mm | 0.0364 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 25.4599 | mm | 0.102 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 71.7835 | mm | 0.287 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
