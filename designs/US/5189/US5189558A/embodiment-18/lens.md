# Zoom lens, 8 elements, 6.7 to 50.44 mm, f/1.85 to 2.39

- lens: US5189558A/embodiment-18
- source: US5189558A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.85 to 2.39
- half_field_deg: 25.18 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 8 elements and 3 aspheric surfaces. The focal length is 6.7 to 50.44 mm at f/1.85 to
2.39, with a half field of 25.18 to 3.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.85 | 25.18 | 0.6 | 17.862 | 4.63 | 5.182 |
| 2 | 18.38 | 1.99 | 9.72 | 10.393 | 8.069 | 2.982 | 6.83 |
| 3 | 50.44 | 2.39 | 3.57 | 17.462 | 1 | 8.312 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.6985 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 13.7089 | 0.09 | air |  |
| 3 | 13.8901 | 6.2 | 1.6968 / 55.52 | element 2 |
| 4 | 1092.6801 | d4 | air | asphere |
| 5 | 46.5765 | 0.9 | 1.7725 / 49.66 | element 3 |
| 6 | 5.8624 | 2.97 | air |  |
| 7 | -16.4818 | 0.8 | 1.60311 / 60.7 | element 4 |
| 8 | 19.2213 | 0.15 | air |  |
| 9 | 11.9035 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | 61.8455 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 6.74 | 4 | 1.58913 / 60.97 | element 6, asphere |
| 13 | -47.9719 | 0.15 | air |  |
| 14 | 13.2398 | 0.8 | 1.84666 / 23.78 | element 7 |
| 15 | 5.7647 | d15 | air |  |
| 16 | 10.394 | 2.8 | 1.58913 / 60.97 | element 8, asphere |
| 17 | -41.4945 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 19 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 22 | infinity | 1.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.564E-06 | 1.3214E-08 | -2.3383E-10 |
| 12 | 0 | -3.491E-04 | -1.2936E-06 | -1.9996E-07 |
| 16 | 0 | -2.2649E-05 | -7.7421E-06 | 2.5529E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 18.38 | mm | 0.0735 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 50.44 | mm | 0.202 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
