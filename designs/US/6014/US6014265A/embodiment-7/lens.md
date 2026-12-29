# Zoom lens, 6 elements, 30.5 to 87 mm, f/4.62 to 11.79

- lens: US6014265A/embodiment-7
- source: US6014265A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.5 to 87
- f_number: 4.62 to 11.79
- half_field_deg: 29 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 4 aspheric surfaces. The focal length is 30.5 to 87 mm at f/4.62 to 11.79, with a half field of
29 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 30.5 | 4.62 | 29 | 2.636 | 4.29 | 17.148 | 6.891 |
| 2 | 50 | 7.49 | 19.1 | 9.81 | 0.484 | 7.321 | 31.533 |
| 3 | 87 | 11.79 | 11.3 | 21.425 | 0.8 | 1 | 69.988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.265 | 2.877 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 16.408 | d2 | air |  |
| 3 | -40.18 | 5 | 1.84666 / 23.78 | element 2, asphere |
| 4 | -33.347 | d4 | air |  |
| 5 | infinity | 1.363 | air | stop |
| 6 | -12.206 | 1.5 | 1.84666 / 23.78 | element 3 |
| 7 | -24.83 | 0.2 | air |  |
| 8 | 111.808 | 4.395 | 1.7432 / 49.34 | element 4 |
| 9 | -13.524 | d9 | air | asphere |
| 10 | -28.673 | 0.3 | 1.52288 / 52.5 | element 5, asphere |
| 11 | -28.814 | 1.5 | 1.48749 / 70.23 | element 6 |
| 12 | 34.894 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.04241 | -1.95169E-06 | -5.29827E-08 | 1.31657E-09 | -1.16614E-11 |
| 3 | 0 | -3.73845E-05 | 4.21185E-07 | -9.35462E-09 | 8.25452E-11 |
| 9 | 0 | 5.79527E-05 | -2.68017E-07 | 4.14949E-08 | -2.00555E-09 |
| 10 | 2.28144 | 5.91867E-05 | -9.37737E-07 | 1.10034E-08 | -5.1776E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.5 | mm | 0.122 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
