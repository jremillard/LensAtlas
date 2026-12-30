# Zoom lens, 5 elements, 38.09 to 69.89 mm, f/5.49 to 10.08

- lens: US5786945A/example-8
- source: US5786945A
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.09 to 69.89
- f_number: 5.49 to 10.08
- half_field_deg: 28.97 to 17.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 38.09 to 69.89 mm at f/5.49 to 10.08, with a half field of
28.97 to 17.24 degrees. The table gives 3 positions.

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
| 1 | 38.09 | 5.49 | 28.97 | 10.61 | 7.092289 |
| 2 | 51.39 | 7.41 | 22.73 | 5.499 | 20.029245 |
| 3 | 69.89 | 10.08 | 17.24 | 1.63 | 38.003976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.5652 | 2.0588 | 1.7552 / 27.51 | element 1 |
| 2 | -39.3687 | 0.2 | air |  |
| 3 | 37.3468 | 10.3615 | 1.51633 / 64.15 | element 2, asphere |
| 4 | -17.7613 | 2.1758 | air |  |
| 5 | 3962.9778 | 2.9868 | 1.60311 / 60.68 | element 3 |
| 6 | -68.0992 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -120 | 1.959 | 1.60311 / 60.68 | element 4, asphere |
| 9 | -182 | 8.4945 | air |  |
| 10 | -10.3856 | 2.0911 | 1.6968 / 55.53 | element 5 |
| 11 | -23.2689 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.2662E-05 | -3.2023E-07 | 1.047E-09 | -4.545E-12 |
| 8 | 0 | 3.9428E-05 | 7.9603E-07 | -1.5022E-08 | 1.3151E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.09 | mm | 0.152 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.093 | mm | 0.0284 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 51.39 | mm | 0.206 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.03 | mm | 0.0801 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 69.89 | mm | 0.28 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.004 | mm | 0.152 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
