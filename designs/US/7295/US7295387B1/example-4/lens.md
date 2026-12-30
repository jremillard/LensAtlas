# Zoom lens, 12 elements, 5.1 to 29.4 mm, f/2.96 to 4.1

- lens: US7295387B1/example-4
- source: US7295387B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 29.4
- f_number: 2.96 to 4.1
- half_field_deg: 33.3 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Lens optical system". It has 12 elements and 5
aspheric surfaces. The focal length is 5.1 to 29.4 mm at f/2.96 to 4.1, with a half field of 33.3 to
6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.96 | 33.3 | 0.5 | 10.4 | 5.1 | 1 |
| 2 | 12 | 3.4 | 14.5 | 6.1 | 4.8 | 2.6 | 3.4 |
| 3 | 29.4 | 4.1 | 6 | 10.4 | 0.5 | 0.2 | 5.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.91 | 0.8 | 1.833 / 21 | element 1 |
| 2 | 24.95 | 3.01 | 1.733 / 52.3 | element 2 |
| 3 | -88.4 | 0.1 | air |  |
| 4 | 14.5 | 1.79 | 1.659 / 55.5 | element 3 |
| 5 | 30.07 | d5 | air |  |
| 6 | 63.22 | 0.75 | 1.773 / 49.8 | element 4, asphere |
| 7 | 7.36 | 2.68 | air | asphere |
| 8 | -8.19 | 0.7 | 1.773 / 49.8 | element 5 |
| 9 | 8.49 | 0.01 | 1.514 / 57 | element 6 |
| 10 | 8.49 | 1.35 | 1.833 / 21 | element 7 |
| 11 | -101.05 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 10.71 | 1.58 | 1.722 / 51.4 | element 8 |
| 14 | -18.1 | 0.01 | 1.514 / 57 | element 9 |
| 15 | -18.1 | 1 | 1.847 / 23.8 | element 10 |
| 16 | 95.26 | d16 | air | asphere |
| 17 | 5.58 | 3.13 | 1.7 / 49.6 | element 11 |
| 18 | -23.43 | 0.1 | air |  |
| 19 | -95.4 | 1 | 1.847 / 23.8 | element 12, asphere |
| 20 | 9.41 | d20 | air | asphere |
| 21 | infinity | 3.4 | 1.517 / 64.1 |  |
| 22 | infinity | 4.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.67E-04 | -1.15E-05 | 8.18E-08 | 0 |
| 7 | 0 | 8.54E-04 | 1.62E-05 | 5.77E-07 | 0 |
| 16 | 0 | 9.53E-05 | 2.01E-05 | -4.61E-06 | 3.69E-07 |
| 19 | 0 | 1.66E-03 | -1.25E-04 | 1.37E-06 | 0 |
| 20 | 0 | 4.2E-03 | -2.46E-05 | 5.03E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.173 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.61 | mm | 0.041 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.61 | mm | 0.073 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.61 | mm | 0.072 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
