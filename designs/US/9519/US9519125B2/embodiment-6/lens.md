# Zoom lens, 9 elements, 4.45 to 49.55 mm, f/3.22 to 6.58

- lens: US9519125B2/embodiment-6
- source: US9519125B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 49.55
- f_number: 3.22 to 6.58
- half_field_deg: 41.44 to 4.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 9 elements and 6 aspheric surfaces. The focal length is 4.45 to 49.55 mm at
f/3.22 to 6.58, with a half field of 41.44 to 4.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 3.22 | 41.44 | 0.78 | 14.31 | 3.24 | 3.97 |
| 2 | 15.4 | 5.27 | 14.32 | 8.98 | 5.74 | 11.52 | 3.26 |
| 3 | 49.55 | 6.58 | 4.54 | 18.59 | 0.5 | 16.3 | 2.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.86 | 0.68 | 2.001 / 29.13 | element 1 |
| 2 | 11.841 | 3.45 | 1.6968 / 55.46 | element 2 |
| 3 | 219.99 | d3 | air |  |
| 4 | -80.836 | 0.5 | 1.8061 / 40.73 | element 3 |
| 5 | 5.495 | 1.9 | air |  |
| 6 | 19.801 | 0.7 | 1.5312 / 56.51 | element 4, asphere |
| 7 | 8.037 | 0.1 | air | asphere |
| 8 | 7.394 | 1.51 | 2.1042 / 17.02 | element 5 |
| 9 | 10.862 | d9 | air |  |
| 10 | 4.755 | 1.37 | 1.5892 / 60.62 | element 6, asphere |
| 11 | -13.623 | 0.37 | air | asphere |
| 12 | 7.08 | 1.1 | 1.8061 / 33.27 | element 7 |
| 13 | 49.174 | 0.36 | 1.8052 / 25.46 | element 8 |
| 14 | 3.418 | d14 | air |  |
| 15 | 32.056 | 1.75 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -12.953 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 16.12263 | -1.64214E-03 | 9.23698E-05 | -2.64513E-06 | 2.99956E-08 |
| 7 | 1.45248 | -2.14868E-03 | 1.15364E-04 | -4.62524E-06 | 6.04166E-08 |
| 10 | -0.69228 | -4.34105E-04 | 1.81358E-05 | -3.53997E-06 | 0 |
| 11 | -8.45476 | 8.77873E-05 | 4.68967E-05 | -1.21999E-05 | 6.41493E-07 |
| 15 | -1.239 | 1.07022E-03 | -1.32833E-04 | 6.74478E-06 | -1.29292E-07 |
| 16 | -0.53066 | 1.54529E-03 | -1.75592E-04 | 8.08269E-06 | -1.43376E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 15.4 | mm | 0.0616 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 49.55 | mm | 0.198 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
