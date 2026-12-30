# Zoom projection lens, 13 elements, 8.1 to 9.4 mm, f/1.8 to 1.9

- lens: US7755843B2/table-3
- source: US7755843B2
- example: Table 3, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.1 to 9.4
- f_number: 1.8 to 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image projection
apparatus having the same". It has 13 elements and 4 aspheric surfaces. The focal length is 8.1 to
9.4 mm at f/1.8 to 1.9. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 1.8 | not given | 32.092 | 41.461 | 36.41 | 3.4 |
| 2 | 9.4 | 1.9 | not given | 28.791 | 36.12 | 48.051 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.615 | 4.5 | 1.6968 / 55.5 | element 1 |
| 2 | 39.928 | 10.036 | air |  |
| 3 | 60.548 | 3.979 | 1.8061 / 40.9 | element 2 |
| 4 | 31.709 | 12.063 | air |  |
| 5 | 145.091 | 4.1 | 1.52996 / 55.8 | element 3, asphere |
| 6 | 29.343 | 14.395 | air | asphere |
| 7 | -126.313 | 2.7 | 1.48749 / 70.2 | element 4 |
| 8 | 47.436 | d8 | air |  |
| 9 | 409.828 | 9.5 | 1.834 / 37.2 | element 5 |
| 10 | -79.798 | d10 | air |  |
| 11 | 175.525 | 12.5 | 1.6968 / 55.5 | element 6 |
| 12 | -50.802 | 2.5 | 1.84666 / 23.8 | element 7 |
| 13 | -86.365 | d13 | air |  |
| 14 | infinity | 0.851 | air | stop |
| 15 | -43.509 | 2.731 | 1.7552 / 27.5 | element 8 |
| 16 | -19.132 | 1.7 | 1.834 / 37.2 | element 9 |
| 17 | -289.07 | d17 | air |  |
| 18 | 55.338 | 7.096 | 1.48749 / 70.2 | element 10 |
| 19 | -14.01 | 1.7 | 1.834 / 37.2 | element 11 |
| 20 | -153.978 | 0.15 | air |  |
| 21 | 50.383 | 8 | 1.48749 / 70.2 | element 12 |
| 22 | -22.123 | 0.636 | air |  |
| 23 | -177.536 | 4.5 | 1.58313 / 59.4 | element 13, asphere |
| 24 | -26.275 | 1 | air | asphere |
| 25 | infinity | 27.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 9.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 2.16E-05 | -3.663E-08 | 4.387E-11 | -3.115E-14 | 8.363E-18 |
| 6 | 0 | 1.525E-05 | -3.888E-08 | 1.461E-11 | -2.185E-15 | -1.166E-17 |
| 23 | 0 | -2.248E-05 | -5.03E-08 | 4.489E-10 | -9.061E-13 | 2.194E-17 |
| 24 | 0 | 4.398E-06 | -3.465E-08 | 3.882E-10 | -5.031E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
