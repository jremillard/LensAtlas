# Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.7 to 8.1

- lens: US5166828A/embodiment-5
- source: US5166828A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 3.7 to 8.1
- half_field_deg: 28.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
one aspheric surface. The focal length is 39.33 to 101.33 mm at f/3.7 to 8.1, with a half field of
28.8 to 12.05 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.33 | 3.7 | 28.8 | 5.561 | 12.595 | 7.838501 |
| 2 | 63.13 | 5.4 | 18.9 | 11.525 | 6.632 | 24.935203 |
| 3 | 101.33 | 8.1 | 12.05 | 15.737 | 2.419 | 51.866252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.519 | 1.08 | 1.80518 / 25.43 | element 1 |
| 2 | 20.507 | 0.5 | air |  |
| 3 | 15.816 | 3.21 | 1.48749 / 70.2 | element 2 |
| 4 | 37.123 | d4 | air |  |
| 5 | infinity | 1.65 | air | stop |
| 6 | -16.44 | 0.88 | 1.6968 / 55.52 | element 3 |
| 7 | 347.125 | 0.2 | air |  |
| 8 | 15.296 | 3.76 | 1.58362 / 30.37 | element 4 |
| 9 | 17.735 | 1.2 | air |  |
| 10 | 60.199 | 1.69 | 1.5725 / 57.76 | element 5 |
| 11 | -44.941 | 0.2 | air | asphere |
| 12 | 37.393 | 1 | 1.76182 / 26.55 | element 6 |
| 13 | 19.215 | 4.01 | 1.6516 / 58.52 | element 7 |
| 14 | -21.697 | d14 | air |  |
| 15 | -24.68 | 2.29 | 1.84666 / 23.78 | element 8 |
| 16 | -18.05 | 0.2 | air |  |
| 17 | -20.99 | 1.51 | 1.6968 / 55.52 | element 9 |
| 18 | -376.759 | 2.3 | air |  |
| 19 | -31.73 | 1.76 | 1.6516 / 58.52 | element 10 |
| 20 | 361.542 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 6.6366E-05 | 4.2721E-09 | 1.1864E-08 | -7.4229E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.84 | mm | 0.0314 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.94 | mm | 0.0998 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.86 | mm | 0.207 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
