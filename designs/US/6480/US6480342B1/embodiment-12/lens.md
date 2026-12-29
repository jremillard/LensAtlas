# Zoom lens, 6 elements, 39.32 to 111.114 mm, f/4.76 to 11.23

- lens: US6480342B1/embodiment-12
- source: US6480342B1
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.32 to 111.114
- f_number: 4.76 to 11.23
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39.32 to 111.114 mm at f/4.76 to 11.23. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.32 | 4.76 | not given | 13.18 | 9.9 |
| 2 | 62.37 | 6.99 | not given | 6.8 | 30.43 |
| 3 | 111.114 | 11.23 | not given | 2.03 | 73.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.331 | 1.5 | 1.8061 / 40.73 | element 1 |
| 2 | 57.811 | 3.68 | air | asphere |
| 3 | 148.429 | 1.4 | 1.69895 / 30.13 | element 2 |
| 4 | 21.544 | 2.2 | air |  |
| 5 | 31.905 | 4.14 | 1.53996 / 59.46 | element 3 |
| 6 | -12.58 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -68.507 | 2 | 1.52542 / 55.78 | element 4, asphere |
| 9 | -143.54 | 0.55 | air |  |
| 10 | 208.373 | 2.94 | 1.58144 / 40.75 | element 5 |
| 11 | -57.945 | 4.12 | air |  |
| 12 | -10.79 | 1.4 | 1.6968 / 55.53 | element 6 |
| 13 | -53.119 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 69.088 | 3.91897E-05 | 7.91371E-07 | -5.3086E-08 | 1.81211E-09 | -2.68485E-11 |
| 8 | -98.217 | 2.97785E-05 | 2.24204E-07 | 1.98202E-08 | -3.37356E-10 | 2.03373E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.32 | mm | 0.157 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 62.37 | mm | 0.249 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 111.114 | mm | 0.444 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
