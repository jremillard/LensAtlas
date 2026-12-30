# Zoom lens, 19 elements, 24.726 to 116.003 mm, f/3.66 to 5.83

- lens: US12339428B2/example-10
- source: US12339428B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 24.726 to 116.003
- f_number: 3.66 to 5.83
- half_field_deg: 42.43 to 10.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 19 elements and 2 aspheric surfaces. The focal
length is 24.726 to 116.003 mm at f/3.66 to 5.83, with a half field of 42.43 to 10.17 degrees. The
table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d27 | d30 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72617 | 3.66063 | 42.4342 | 1.5 | 17.00636 | 9.28353 | 2.84012 | 7.97989 | 11.705935 |
| 2 | 50.0105 | 4.51062 | 22.4477 | 23.91054 | 9.20443 | 3.49337 | 1.14718 | 15.46299 | 19.237903 |
| 3 | 85.01086 | 5.00831 | 13.6619 | 40.85381 | 4.57783 | 1.15783 | 1.49326 | 17.45245 | 28.619442 |
| 4 | 116.0034 | 5.83006 | 10.1739 | 47.19819 | 1.5 | 0.3 | 3.00287 | 16.80067 | 36.512438 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 108.2337 | 4.6568 | 1.48749 / 70.32 | element 2 |
| 3 | 1133.5711 | 0.1 | air |  |
| 4 | 68.7807 | 5.7029 | 1.48749 / 70.32 | element 3 |
| 5 | 816.519 | d5 | air |  |
| 6 | 102.0974 | 1.2 | 1.816 / 46.59 | element 4 |
| 7 | 17.6075 | 4.976 | air |  |
| 8 | -59.3363 | 1.1 | 1.659368 / 51.28 | element 5 |
| 9 | 81.2225 | 0.1 | air |  |
| 10 | 29.1388 | 3.9898 | 1.84666 / 23.8 | element 6 |
| 11 | -107.811 | 0.8213 | air |  |
| 12 | -38.46 | 1 | 1.816 / 46.59 | element 7 |
| 13 | 157.0586 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 41.9442 | 2.5619 | 1.90265 / 35.72 | element 8 |
| 16 | 552.5411 | 0.5 | air |  |
| 17 | 41.0223 | 0.9 | 2.001 / 29.12 | element 9 |
| 18 | 23.07 | 4.02 | 1.57957 / 53.74 | element 10 |
| 19 | -69.7834 | 1.5452 | air |  |
| 20 | -27.7457 | 1 | 1.95375 / 32.33 | element 11 |
| 21 | -68.0384 | d21 | air |  |
| 22 | 33.5256 | 5.946 | 1.816 / 46.59 | element 12 |
| 23 | -23.9703 | 1 | 1.85026 / 32.35 | element 13 |
| 24 | -83.2531 | 0.1 | air |  |
| 25 | 30.5301 | 1.1 | 1.85026 / 32.35 | element 14 |
| 26 | 14.881 | 10.3852 | 1.48749 / 70.32 | element 15 |
| 27 | -119.0936 | d27 | air | asphere |
| 28 | 81.389 | 3.7144 | 1.84666 / 23.8 | element 16 |
| 29 | -48.0181 | 1 | 1.83481 / 42.73 | element 17 |
| 30 | 23.7254 | d30 | air | asphere |
| 31 | -24.5058 | 1.4 | 1.816 / 46.59 | element 18 |
| 32 | -48.4638 | 0.1 | air |  |
| 33 | 142.4943 | 3.2707 | 1.68376 / 37.57 | element 19 |
| 34 | -160 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 27 | 0 | 4.39579E-05 | -4.15837E-09 | 6.65149E-10 |
| 30 | 0 | -2.71688E-06 | 1.79186E-08 | -3.84607E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72617 | mm | 0.0989 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.70601 | mm | 0.0468 | printed | lens table of Example 10 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.4342 deg, position 1 | 20.54 | mm | 0.411 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 50.0105 | mm | 0.2 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.23807 | mm | 0.077 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 85.01086 | mm | 0.34 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.61979 | mm | 0.114 | printed | lens table of Example 10 in text.md |
| f_4 | focal length | position 4 | 116.0034 | mm | 0.464 | printed | lens table of Example 10 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 36.51305 | mm | 0.146 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
