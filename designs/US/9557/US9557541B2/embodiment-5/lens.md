# Zoom lens, 13 elements, 3.583 to 102.011 mm, f/1.45 to 3.82

- lens: US9557541B2/embodiment-5
- source: US9557541B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.583 to 102.011
- f_number: 1.45 to 3.82
- half_field_deg: 34.37 to 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system and photographing
apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 3.583 to 102.011 mm at
f/1.45 to 3.82, with a half field of 34.37 to 1.38 degrees. The table gives 3 positions.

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
| 1 | 3.583 | 1.45 | 34.37 | 0.65 | 28.793 | 7.405 | 6.068 |
| 2 | 37.875 | 3.09 | 3.7 | 23.494 | 5.948 | 3.092 | 10.381 |
| 3 | 102.011 | 3.82 | 1.38 | 27.521 | 1.921 | 11.67 | 1.803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.358 | 1.4 | 1.8 / 29.84 | element 1 |
| 2 | 37.513 | 7.15 | 1.497 / 81.61 | element 2 |
| 3 | -297.156 | 0.2 | air |  |
| 4 | 39.76 | 4.54 | 1.497 / 81.61 | element 3 |
| 5 | 313.113 | 0.15 | air |  |
| 6 | 29.73 | 3.45 | 1.6968 / 55.46 | element 4 |
| 7 | 77.263 | d7 | air |  |
| 8 | 55.345 | 0.8 | 1.883 / 40.81 | element 5 |
| 9 | 6.329 | 3.495 | air |  |
| 10 | -15.344 | 0.6 | 1.883 / 40.81 | element 6 |
| 11 | 27.08 | 0.444 | air |  |
| 12 | 16.96 | 3.19 | 1.84666 / 23.78 | element 7 |
| 13 | -16.96 | 0.6 | 1.7725 / 49.62 | element 8 |
| 14 | -280.185 | d14 | air |  |
| 15 | 15 | 0.35 | air |  |
| 16 | 11.688 | 3.66 | 1.68997 / 53 | element 9, asphere |
| 17 | -408.92 | 0.15 | air |  |
| 18 | 18.522 | 3.78 | 1.51633 / 64.14 | element 10 |
| 19 | 39.174 | 1.04 | 1.90366 / 31.32 | element 11 |
| 20 | 9.458 | d20 | air |  |
| 21 | 11.65 | 4.13 | 1.61881 / 63.86 | element 12, asphere |
| 22 | -7.762 | 0.74 | 1.84666 / 23.78 | element 13 |
| 23 | -13.694 | d23 | air |  |
| 24 | infinity | 2.41 | 1.51633 / 64.14 |  |
| 25 | infinity | 2.672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -8.31E-05 | 3.48E-07 | -2.06E-08 | 1.93E-10 |
| 21 | 0 | -1.34E-04 | -1.1E-06 | 8.89E-08 | -2.21E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.583 | mm | 0.0143 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.299 | mm | 0.0412 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 37.875 | mm | 0.151 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 102.011 | mm | 0.408 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
