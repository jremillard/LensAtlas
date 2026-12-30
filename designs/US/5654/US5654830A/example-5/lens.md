# Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.2 to 8

- lens: US5654830A/example-5
- source: US5654830A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.3 to 70.2
- f_number: 4.2 to 8
- half_field_deg: 30.8 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 36.3 to 70.2 mm at f/4.2 to 8, with a half field of 30.8 to
17.15 degrees. The table gives 2 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 36.3 | 4.2 | 30.8 | 10.2609 | 9.071654 |
| 2 | 70.2 | 8 | 17.15 | 2.7 | 39.883623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.7735 | 2.82 | 1.84666 / 23.78 | element 1, asphere |
| 2 | 11.4136 | 2.53 | air |  |
| 3 | 12.728 | 1.95 | 1.6727 / 32.1 | element 2, asphere |
| 4 | 15.8246 | 1.19 | air |  |
| 5 | 566.7798 | 3.22 | 1.58913 / 61.18 | element 3 |
| 6 | -11.1298 | 1.81 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -65.4909 | 5.42 | 1.58423 / 30.49 | element 4, asphere |
| 9 | -29.6285 | 3.38 | air |  |
| 10 | -9.6946 | 1.5 | 1.83481 / 42.72 | element 5 |
| 11 | -29.2649 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.0462E-04 | -3.2445E-07 | -4.2618E-08 | 7.4143E-10 | -6.6159E-12 |
| 3 | 0 | 2.4337E-06 | 5.9652E-07 | -1.4084E-08 | 2.2791E-10 | -2.2537E-12 |
| 8 | 0 | 1.0282E-04 | -1.1596E-06 | 7.3822E-08 | -1.356E-09 | 1.0032E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.07 | mm | 0.0363 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 70.2 | mm | 0.281 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.9 | mm | 0.16 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
