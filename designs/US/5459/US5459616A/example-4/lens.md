# Zoom lens, 6 elements, 39.33 to 67.55 mm, f/4.66 to 8

- lens: US5459616A/example-4
- source: US5459616A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.66 to 8
- half_field_deg: 28.77 to 17.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 6
elements and one aspheric surface. The focal length is 39.33 to 67.55 mm at f/4.66 to 8, with a half
field of 28.77 to 17.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.66 | 28.775 | 12.105 | 10.877614 |
| 2 | 51.54 | 6.1 | 22.74 | 6.93 | 23.838568 |
| 3 | 67.55 | 8 | 17.73 | 2.98 | 40.830052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.253 | 2.42 | 1.6968 / 56.49 | element 1 |
| 2 | 70.677 | 1.53 | air |  |
| 3 | -18.136 | 1.2 | 1.834 / 37.16 | element 2 |
| 4 | 38.558 | 2.01 | air |  |
| 5 | -140.647 | 2.47 | 1.56384 / 60.69 | element 3 |
| 6 | -13.89 | 0.15 | air |  |
| 7 | 35.013 | 3.02 | 1.53358 / 51.56 | element 4 |
| 8 | -43.057 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -34.507 | 3.5 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -17.287 | 3.74 | air |  |
| 12 | -11.077 | 1.6 | 1.72916 / 54.68 | element 6 |
| 13 | -46.556 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0.0105 | 4.658E-05 | 1.8948E-07 | 2.3569E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.88 | mm | 0.0435 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.84 | mm | 0.0954 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.83 | mm | 0.163 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
