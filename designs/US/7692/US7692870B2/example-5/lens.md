# Zoom lens, 13 elements, 1 to 22.521 mm, f/2.88 to 4.4

- lens: US7692870B2/example-5
- source: US7692870B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 22.521
- f_number: 2.88 to 4.4
- half_field_deg: 37.09 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 3 aspheric surfaces. The focal length is 1 to 22.521 mm at f/2.88 to 4.4, with a half
field of 37.09 to 1.75 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 37.09 | 0.14 | 7.982 | 0.299 | 2.474 | 1.087 | 0.222804 |
| 2 | 5.036 | 3.26 | 8.065 | 5.904 | 1.856 | 2.256 | 1.144 | 2.417 | 0.223397 |
| 3 | 10.816 | 3.46 | 3.8 | 7.993 | 0.69 | 3.039 | 0.979 | 2.582 | 0.224674 |
| 4 | 22.521 | 4.4 | 1.745 | 9.144 | 0.298 | 3.43 | 2.46 | 1.101 | 0.230319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.358 | 0.261 | 1.90366 / 31.1 | element 1 |
| 2 | 8.01 | 0.871 | 1.497 / 81.6 | element 2 |
| 3 | -95.889 | 0.037 | air |  |
| 4 | 7.745 | 0.667 | 1.497 / 81.6 | element 3 |
| 5 | 30.201 | d5 | air |  |
| 6 | 9.103 | 0.131 | 1.883 / 40.8 | element 4 |
| 7 | 1.632 | 0.928 | air |  |
| 8 | -5.585 | 0.112 | 1.834 / 37.4 | element 5 |
| 9 | 6.36 | 0.06 | air |  |
| 10 | 3.545 | 0.653 | 1.92286 / 20.8 | element 6 |
| 11 | -20.985 | 0.112 | 1.72 / 50.3 | element 7 |
| 12 | 15.842 | d12 | air |  |
| 13 | infinity | 0.485 | air | stop |
| 14 | 1.561 | 0.653 | 1.497 / 81.6 | element 8 |
| 15 | -8.973 | 0.296 | air |  |
| 16 | 8.067 | 0.186 | 1.68893 / 31.1 | element 9, asphere |
| 17 | 2.797 | d17 | air | asphere |
| 18 | 5.593 | 0.284 | 1.48749 / 70.4 | element 10 |
| 19 | -3.185 | 0.112 | 1.51742 / 52.4 | element 11 |
| 20 | 3.325 | d20 | air |  |
| 21 | 3.552 | 0.43 | 1.883 / 40.8 | element 12, asphere |
| 22 | -4.402 | 0.103 | 1.92286 / 20.8 | element 13 |
| 23 | -78.128 | d23 | air |  |
| 24 | infinity | 0.267 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -3.34259E-02 | 0 | 0 | 0 |
| 17 | 0.1078 | 1.84724E-02 | 2.12785E-02 | 1.03078E-02 | 1.17476E-02 |
| 21 | 0 | -1.92126E-03 | 4.26335E-03 | -4.45547E-03 | 1.70572E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.223 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 5.036 | mm | 0.0201 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.222 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 10.816 | mm | 0.0433 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.222 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 22.521 | mm | 0.0901 | printed | lens table of Example 5 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.222 | mm | 0.0113 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
