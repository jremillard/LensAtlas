# Zoom lens, 7 elements, 17.6 to 50.01 mm, f/3.56 to 5.77

- lens: US7242533B2/example-4
- source: US7242533B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.6 to 50.01
- f_number: 3.56 to 5.77
- half_field_deg: 33.575 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system, and exchangeable
lens and electronic image taking apparatus using the zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 17.6 to 50.01 mm at f/3.56 to 5.77. The table gives 3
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
| 1 | 17.6 | 3.56 | 33.575 | 40.64 | 29.73 |
| 2 | 26.6 | 4.2 | 23.045 | 20.09 | 38.99 |
| 3 | 50.01 | 5.77 | 12.6 | 1.28 | 63.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.517 | 1.8 | 1.58913 / 61.14 | element 1 |
| 2 | 15.319 | 4.23 | air |  |
| 3 | 44.338 | 2.4 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 17.169 | 5.72 | air | asphere |
| 5 | 22.828 | 3.61 | 1.6727 / 32.1 | element 3 |
| 6 | 48.349 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 23.224 | 4.19 | 1.65844 / 50.88 | element 4 |
| 9 | infinity | 5.67 | air |  |
| 10 | -36.893 | 2.03 | 1.76182 / 26.52 | element 5 |
| 11 | 74.746 | 0.3 | air |  |
| 12 | 21.207 | 4 | 1.48749 / 70.23 | element 6 |
| 13 | -46.231 | 4.62 | air |  |
| 14 | -84.886 | 2.5 | 1.52542 / 55.78 | element 7 |
| 15 | -64.507 | d15 | air | asphere |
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
| 3 | 3.078 | 4.74671E-05 | -1.53486E-07 | 2.05563E-10 |
| 4 | -0.434 | 3.99175E-05 | -1.74455E-07 | -4.22291E-10 |
| 15 | -0.33 | 6.04462E-05 | 1.92918E-07 | 4.15648E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.6 | mm | 0.0704 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 26.6 | mm | 0.106 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 50.01 | mm | 0.2 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
