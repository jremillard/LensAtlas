# Zoom lens, 5 elements, 39.26 to 67.21 mm, f/6 to 10.27

- lens: US5786945A/example-4
- source: US5786945A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.26 to 67.21
- f_number: 6 to 10.27
- half_field_deg: 28.19 to 17.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 39.26 to 67.21 mm at f/6 to 10.27, with a half field of 28.19
to 17.85 degrees. The table gives 3 positions.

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
| 1 | 39.26 | 6 | 28.19 | 12.565 | 6.478386 |
| 2 | 51.82 | 7.92 | 22.49 | 6.043 | 20.296517 |
| 3 | 67.21 | 10.27 | 17.85 | 1.377 | 37.220203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0261 | 2.1561 | 1.51633 / 64.15 | element 1 |
| 2 | 23.5368 | 1.8645 | air |  |
| 3 | 428.2562 | 1.362 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 22.1245 | 4.9311 | air |  |
| 5 | 51.4279 | 3.0593 | 1.49241 / 57.66 | element 3 |
| 6 | -15.332 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -52.7977 | 2.3036 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -55 | 8.0453 | air |  |
| 10 | -10.8729 | 1.9507 | 1.49241 / 57.66 | element 5 |
| 11 | -31.3119 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.8469E-05 | -3.4989E-07 | 4.1379E-09 | -3.5902E-11 |
| 8 | 0 | 4.3086E-05 | 3.5935E-07 | -1.3105E-09 | 1.4549E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.26 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.478 | mm | 0.0259 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 51.82 | mm | 0.207 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.296 | mm | 0.0812 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.21 | mm | 0.269 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.22 | mm | 0.149 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
