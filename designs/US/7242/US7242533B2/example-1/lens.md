# Zoom lens, 7 elements, 16.99 to 50.23 mm, f/3.51 to 5.77

- lens: US7242533B2/example-1
- source: US7242533B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.99 to 50.23
- f_number: 3.51 to 5.77
- half_field_deg: 34.67 to 12.535
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system, and exchangeable
lens and electronic image taking apparatus using the zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 16.99 to 50.23 mm at f/3.51 to 5.77. The table gives 3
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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 16.99 | 3.51 | 34.67 | 42 | 28.95 |
| 2 | 27.94 | 4.37 | 21.985 | 17.72 | 40.31 |
| 3 | 50.23 | 5.77 | 12.535 | 1 | 63.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.666 | 2.2 | 1.58913 / 61.14 | element 1 |
| 2 | 15.384 | 4.09 | air |  |
| 3 | 36.862 | 2.4 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 15.84 | 5.67 | air | asphere |
| 5 | 22.47 | 3.74 | 1.6727 / 32.1 | element 3 |
| 6 | 48.57 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 24.102 | 4.3 | 1.65844 / 50.88 | element 4 |
| 9 | infinity | 5.92 | air |  |
| 10 | -33.714 | 1.94 | 1.76182 / 26.52 | element 5 |
| 11 | 99.929 | 0.3 | air |  |
| 12 | 20.32 | 4.08 | 1.48749 / 70.23 | element 6 |
| 13 | -39.677 | 4.7 | air |  |
| 14 | -58.904 | 2.5 | 1.52542 / 55.78 | element 7 |
| 15 | -62.01 | d15 | air | asphere |
| 16 | infinity | 0.62 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.21 | air |  |
| 18 | infinity | 0.45 | 1.542 / 77.4 |  |
| 19 | infinity | 2.8 | 1.54424 / 70.86 |  |
| 20 | infinity | 0.15 | air |  |
| 21 | infinity | 0.76 | 1.5231 / 54.49 |  |
| 22 | infinity | 1.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 3.295 | 4.3236E-05 | -1.7248E-07 | 2.1616E-10 |
| 4 | -0.287 | 3.1576E-05 | -2.0111E-07 | -4.2705E-10 |
| 15 | -0.36 | 6.7369E-05 | 1.8175E-07 | 8.3343E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.99 | mm | 0.068 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 27.94 | mm | 0.112 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 50.23 | mm | 0.201 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
