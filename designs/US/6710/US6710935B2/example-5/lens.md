# Zoom lens, 7 elements, 39.001 to 120.958 mm, f/5.96 to 12.83

- lens: US6710935B2/example-5
- source: US6710935B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.001 to 120.958
- f_number: 5.96 to 12.83
- half_field_deg: 28.5 to 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera using the same".
It has 7 elements and 4 aspheric surfaces. The focal length is 39.001 to 120.958 mm at f/5.96 to
12.83, with a half field of 28.5 to 9.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.001 | 5.96 | 28.5 | 2.65 | 12.97 | 9.721142 |
| 2 | 66.107 | 9.03 | 17.5 | 6.02 | 7.43 | 27.587048 |
| 3 | 120.958 | 12.83 | 9.9 | 12.37 | 1.85 | 57.059528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.155 | 3.43 | 1.497 / 81.54 | element 1 |
| 2 | -48.151 | 1 | 1.84666 / 23.78 | element 2 |
| 3 | -101.27 | d3 | air |  |
| 4 | -11.713 | 1 | 1.788 / 47.37 | element 3 |
| 5 | 8.716 | 3.18 | 1.54814 / 45.79 | element 4 |
| 6 | -31.23 | 0.27 | air |  |
| 7 | 30.728 | 2.99 | 1.58313 / 59.38 | element 5, asphere |
| 8 | -9.846 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -28.558 | 2.5 | 1.58423 / 30.49 | element 6, asphere |
| 11 | -26.035 | 4.32 | air | asphere |
| 12 | -8.738 | 1.5 | 1.741 / 52.64 | element 7 |
| 13 | -26.93 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.59412E-05 | -1.83764E-05 | 1.32295E-06 | -6.73809E-08 | 8.48598E-10 |
| 8 | 0 | 1.04507E-04 | -2.26564E-05 | 1.92669E-06 | -1.01402E-07 | 1.74362E-09 |
| 10 | 0 | 1.73069E-04 | -6.89901E-07 | 3.63145E-08 | -2.12637E-09 | 2.62176E-11 |
| 11 | 0 | 2.54833E-05 | 1.97264E-06 | -8.39671E-08 | 5.62363E-10 | 1.83578E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.001 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 66.107 | mm | 0.264 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 120.958 | mm | 0.484 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.72 | mm | 0.0389 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.61 | mm | 0.11 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.05 | mm | 0.228 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
