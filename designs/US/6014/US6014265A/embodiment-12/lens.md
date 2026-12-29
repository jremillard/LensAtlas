# Zoom lens, 6 elements, 23.3 to 97 mm, f/4.6 to 11.5

- lens: US6014265A/embodiment-12
- source: US6014265A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.3 to 97
- f_number: 4.6 to 11.5
- half_field_deg: 36.8 to 10.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 3 aspheric surfaces. The focal length is 23.3 to 97 mm at f/4.6 to 11.5, with a half field of
36.8 to 10.32 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 23.3 | 4.6 | 36.8 | 0.54306 | 2.14139 | 9.12343 | 4.50047 |
| 2 | 47.7 | 7.3 | 20.79 | 7.07095 | 6.1396 | 4.10938 | 20.40028 |
| 3 | 97 | 11.5 | 10.32 | 12.94157 | 9.46476 | 1.09997 | 50.07177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.8442 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -70.5797 | 0.1449 | air |  |
| 3 | 37.4414 | 3.1808 | 1.48749 / 70.23 | element 2 |
| 4 | -64.0264 | d4 | air |  |
| 5 | 12.7493 | 2.0195 | 1.72825 / 28.46 | element 3, asphere |
| 6 | 18.8406 | 3.0428 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -9.1301 | 1.5428 | 1.80518 / 25.42 | element 4 |
| 9 | -12.3479 | 0.2 | air |  |
| 10 | 19.8198 | 5.2664 | 1.48749 / 70.23 | element 5 |
| 11 | -12.2303 | d11 | air | asphere |
| 12 | -9.6622 | 1.5 | 1.72916 / 54.68 | element 6, asphere |
| 13 | 1270.6906 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 5.4751E-06 | 3.0824E-07 | -4.825E-09 | -1.8072E-13 |
| 11 | -0.0649 | 1.9397E-04 | 1.0963E-06 | -5.2102E-08 | 7.7101E-10 |
| 12 | -1.1814 | 5.8573E-05 | 2.7718E-07 | -1.7293E-08 | 3.3709E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 47.7 | mm | 0.191 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
