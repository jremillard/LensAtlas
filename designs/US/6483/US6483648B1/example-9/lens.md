# Zoom lens, 13 elements, 14.778 to 150.6 mm, f/3.64 to 4.94

- lens: US6483648B1/example-9
- source: US6483648B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.778 to 150.6
- f_number: 3.64 to 4.94
- half_field_deg: 36.35 to 3.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 13 elements and 6
aspheric surfaces. The focal length is 14.778 to 150.6 mm at f/3.64 to 4.94, with a half field of
36.35 to 3.8 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.778 | 3.64 | 36.35 | 1.2 | 23.4 | 2.451 | 19.769 | 35.808103 |
| 2 | 46.77 | 4.014 | 12.2 | 21.921 | 7.912 | 10.698 | 13.712 | 50.477842 |
| 3 | 150.6 | 4.937 | 3.8 | 35 | 1.122 | 36.234 | 1.9 | 56.546477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.424 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 47.356 | 7.922 | 1.60311 / 60.64 | element 2 |
| 3 | -742.088 | 0.1 | air |  |
| 4 | 40.057 | 6.758 | 1.497 / 81.54 | element 3 |
| 5 | 162.073 | d5 | air |  |
| 6 | 159.491 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 15.691 | 5.378 | air |  |
| 8 | -32.417 | 0.85 | 1.801 / 34.97 | element 5, asphere |
| 9 | 24.145 | 0.1 | air |  |
| 10 | 24.714 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -22.131 | 0.386 | air |  |
| 12 | -19.147 | 0.8 | 1.741 / 52.64 | element 7 |
| 13 | 103.786 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 20.649 | 3.985 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -27.135 | d16 | air |  |
| 17 | -40.322 | 0.8 | 1.84666 / 23.78 | element 9, asphere |
| 18 | -47.342 | 0.8 | 1.6968 / 55.53 | element 10 |
| 19 | 104.936 | d19 | air |  |
| 20 | 32.117 | 6.314 | 1.497 / 81.54 | element 11 |
| 21 | -33.356 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | -188.199 | 0.1 | air |  |
| 23 | 70.676 | 3.245 | 1.60311 / 60.64 | element 13, asphere |
| 24 | -51.964 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.2395E-05 | 6.5047E-09 | 1.623E-10 | 0 |
| 8 | 0 | -1.2587E-05 | -6.5323E-08 | -1.2827E-09 | 1.1688E-11 |
| 15 | 0 | -2.8214E-05 | -3.8761E-08 | 3.6238E-10 | -2.8253E-12 |
| 17 | 0 | 0 | 3.7342E-08 | -7.492E-10 | 3.622E-12 |
| 23 | 0 | -5.8598E-06 | -1.1898E-08 | -1.0512E-10 | -8.2744E-14 |
| 24 | 0 | 8.6207E-06 | -8.5201E-09 | -1.4232E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.778 | mm | 0.0591 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.808 | mm | 0.143 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 46.77 | mm | 0.187 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.476 | mm | 0.202 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 150.6 | mm | 0.602 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.542 | mm | 0.226 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
