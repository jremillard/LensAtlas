# Zoom lens, 7 elements, 17.85 to 44.18 mm, f/3.56 to 5.65

- lens: US7242533B2/example-2
- source: US7242533B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.85 to 44.18
- f_number: 3.56 to 5.65
- half_field_deg: 33.18 to 14.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system, and exchangeable
lens and electronic image taking apparatus using the zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 17.85 to 44.18 mm at f/3.56 to 5.65. The table gives 3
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
| 1 | 17.85 | 3.56 | 33.18 | 39.26 | 29.98 |
| 2 | 26.6 | 4.27 | 23.065 | 19.74 | 39.03 |
| 3 | 44.18 | 5.65 | 14.22 | 3.9 | 57.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.207 | 1.8 | 1.58913 / 61.14 | element 1 |
| 2 | 14.792 | 4.95 | air |  |
| 3 | 53.628 | 2.4 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 18.49 | 5.21 | air | asphere |
| 5 | 22.802 | 3.75 | 1.6727 / 32.1 | element 3 |
| 6 | 49.181 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 22.294 | 4.03 | 1.65844 / 50.88 | element 4 |
| 9 | -481.314 | 5.22 | air |  |
| 10 | -34.674 | 2.25 | 1.76182 / 26.52 | element 5 |
| 11 | 73.003 | 0.5 | air |  |
| 12 | 23.85 | 3.94 | 1.48749 / 70.23 | element 6 |
| 13 | -41.25 | 4.61 | air |  |
| 14 | -66.092 | 2.5 | 1.52542 / 55.78 | element 7 |
| 15 | -52.926 | d15 | air | asphere |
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
| 3 | 3.06 | 5.62956E-05 | -1.74033E-07 | 2.70187E-10 |
| 4 | -0.433 | 4.68598E-05 | -1.94817E-07 | -4.61179E-10 |
| 15 | -0.325 | 5.46162E-05 | 1.70528E-07 | 3.21557E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.85 | mm | 0.0714 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 26.6 | mm | 0.106 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 44.18 | mm | 0.177 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
