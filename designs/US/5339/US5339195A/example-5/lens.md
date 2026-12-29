# Zoom lens, 7 elements, 36 to 68 mm, f/4.82 to 7

- lens: US5339195A/example-5
- source: US5339195A
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.82 to 7
- half_field_deg: 30.96 to 17.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two unit zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 36 to 68 mm at f/4.82 to 7, with a half field
of 30.96 to 17.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | 4.82 | 30.96 | 22.241 | 27.520073 |
| 2 | 49.5 | 5.74 | 23.57 | 11.67 | 35.46821 |
| 3 | 68 | 7 | 17.62 | 4.001 | 46.359806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.067 | 1.5 | 1.7725 / 49.66 | element 1 |
| 2 | 17.345 | 4.8 | air | asphere |
| 3 | 20.258 | 2.9 | 1.80518 / 25.43 | element 2 |
| 4 | 29.896 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 12.032 | 4.33 | 1.48749 / 70.2 | element 3, asphere |
| 7 | -40.749 | 1.62 | air |  |
| 8 | -22.492 | 1.2 | 1.80518 / 25.43 | element 4 |
| 9 | 59.885 | 2.14 | 1.56444 / 43.78 | element 5 |
| 10 | -28.101 | 3.6 | air |  |
| 11 | -210.785 | 2.49 | 1.84666 / 23.78 | element 6 |
| 12 | -36.981 | 7.64 | air |  |
| 13 | -8.94 | 1.5 | 1.72916 / 54.68 | element 7 |
| 14 | -17.483 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.5258E-06 | 9.5586E-09 | -1.4887E-10 | 0 |
| 6 | 0 | -3.1976E-05 | -4.7847E-08 | -3.2988E-09 | 2.5768E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.52 | mm | 0.11 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.47 | mm | 0.142 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.36 | mm | 0.185 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
