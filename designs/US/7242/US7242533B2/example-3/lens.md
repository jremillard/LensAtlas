# Zoom lens, 7 elements, 17.8 to 49 mm, f/3.56 to 5.77

- lens: US7242533B2/example-3
- source: US7242533B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.8 to 49
- f_number: 3.56 to 5.77
- half_field_deg: 33.225 to 12.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system, and exchangeable
lens and electronic image taking apparatus using the zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 17.8 to 49 mm at f/3.56 to 5.77. The table gives 3 positions.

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
| 1 | 17.8 | 3.56 | 33.225 | 43.65 | 29.76 |
| 2 | 26.6 | 4.14 | 23.06 | 23 | 38.52 |
| 3 | 49 | 5.77 | 12.85 | 3.9 | 60.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.69 | 1.96 | 1.72916 / 54.68 | element 1 |
| 2 | 16.291 | 4.21 | air |  |
| 3 | 57.893 | 2.4 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 18.535 | 5.17 | air | asphere |
| 5 | 23.233 | 3.7 | 1.68893 / 31.07 | element 3 |
| 6 | 51.199 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 20.927 | 4 | 1.65844 / 50.88 | element 4 |
| 9 | 290.639 | 4.74 | air |  |
| 10 | -34.47 | 2.22 | 1.76182 / 26.52 | element 5 |
| 11 | 102.805 | 0.5 | air |  |
| 12 | 23.295 | 3.88 | 1.48749 / 70.23 | element 6 |
| 13 | -30.741 | 4.24 | air |  |
| 14 | -32.563 | 2.5 | 1.52542 / 55.78 | element 7 |
| 15 | -49.27 | d15 | air | asphere |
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
| 3 | 3.06 | 3.22194E-05 | -7.98024E-08 | 8.51384E-11 |
| 4 | -0.434 | 2.55987E-05 | -9.40307E-08 | -2.87017E-10 |
| 15 | -0.326 | 6.52226E-05 | 2.2066E-07 | 2.99119E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 26.6 | mm | 0.106 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
