# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-11
- source: US5684638A
- example: Example 11, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having high zoom
ratio". It has 5 elements and 3 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to 9.2,
with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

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
| 1 | 38 | 4.6 | 29.6 | 16.994 | 8.073173 |
| 2 | 63 | 6.5 | 18.9 | 8.269 | 32.550307 |
| 3 | 105 | 9.2 | 11.6 | 2.964 | 73.673316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.087 | 2 | 1.741 / 52.68 | element 1 |
| 2 | 34.689 | 4.3 | air | asphere |
| 3 | 41.615 | 6.7 | 1.7552 / 27.51 | element 2 |
| 4 | 19.649 | 0.9 | air |  |
| 5 | 24.048 | 6.6 | 1.62041 / 60.27 | element 3 |
| 6 | -16.299 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -94.32 | 3 | 1.58423 / 30.49 | element 4, asphere |
| 9 | -40.187 | 5 | air | asphere |
| 10 | -12.623 | 1.8 | 1.72916 / 54.68 | element 5 |
| 11 | -59.388 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.3869E-05 | 3.2534E-07 | 1.6012E-10 | 2.722E-11 |
| 8 | 0 | 6.8181E-05 | 2.4774E-07 | 6.3202E-09 | -1.4888E-11 |
| 9 | 0 | 3.1685E-05 | 2.5345E-07 | 1.265E-09 | 4.2031E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.6 | mm | 0.13 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.7 | mm | 0.295 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
