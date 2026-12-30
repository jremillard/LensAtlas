# Zoom lens, 13 elements, 4.64 to 83.57 mm, f/1.85 to 2.88

- lens: US8238037B2/example-2
- source: US8238037B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 83.57
- f_number: 1.85 to 2.88
- half_field_deg: 36.78 to 2.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image pickup apparatus having zoom lens". It
has 13 elements and 2 aspheric surfaces. The focal length is 4.64 to 83.57 mm at f/1.85 to 2.88,
with a half field of 36.78 to 2.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d24 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.64 | 1.85 | 36.78 | 0.9 | 30.7 | 16.25 | 2.24 | 4.46 | 4.1 | 0.008966 |
| 2 | 38.45 | 2.65 | 5.16 | 35.52 | 6.36 | 2.11 | 6.11 | 7 | 8.88 | -0.001404 |
| 3 | 83.57 | 2.88 | 2.38 | 43.01 | 1.99 | 2.82 | 2.27 | 16.51 | 4.86 | 0.014886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.253 | 1.75 | 2.00069 / 25.5 | element 1 |
| 2 | 39.845 | 6.2 | 1.497 / 81.5 | element 2 |
| 3 | -1552.738 | 0.2 | air |  |
| 4 | 42.719 | 3.75 | 1.60311 / 60.6 | element 3 |
| 5 | 133.123 | d5 | air |  |
| 6 | 89.992 | 1.1 | 1.883 / 40.8 | element 4 |
| 7 | 11.839 | 2.84 | air |  |
| 8 | 59.599 | 0.9 | 1.84666 / 23.9 | element 5 |
| 9 | 12.057 | 3.79 | air |  |
| 10 | -23.709 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | 200.118 | 0.1 | air |  |
| 12 | 29.455 | 3 | 1.92286 / 18.9 | element 7 |
| 13 | -38.878 | d13 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 14.23 | 3.15 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -105.52 | 5.65 | air | asphere |
| 17 | 82.788 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 13.314 | 0.38 | air |  |
| 19 | 19.886 | 2.2 | 1.713 / 53.9 | element 10 |
| 20 | -33.781 | d20 | air |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 1.95 | air |  |
| 23 | 416.826 | 0.7 | 1.48749 / 70.2 | element 11 |
| 24 | 30.733 | d24 | air |  |
| 25 | 16.298 | 3.25 | 1.713 / 53.9 | element 12 |
| 26 | -22.586 | 0.7 | 1.84666 / 23.9 | element 13 |
| 27 | -339.548 | d27 | air |  |
| 28 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 29 | infinity | 2 | air |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 15 | -0.690664 | -3.93291E-08 | -4.98565E-08 | -4.26333E-10 |
| 16 | -219.665 | 6.85141E-07 | -8.23653E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.39 | mm | 0.0296 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 38.45 | mm | 0.154 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.16 | mm | 0.0486 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 83.57 | mm | 0.334 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.15 | mm | 0.0418 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
