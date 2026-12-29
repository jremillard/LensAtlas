# Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 6.81

- lens: US5353160A/example-4
- source: US5353160A
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 5.6 to 6.81
- half_field_deg: 28.4 to 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 4 elements and 3 aspheric surfaces. The focal length is 40 to 60 mm at f/5.6 to 6.81, with a
half field of 28.4 to 19.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 40 | 5.6 | 28.4 | 3.426 | 9.174 | 10.872309 |
| 2 | 49 | 6.19 | 23.8 | 6.976 | 5.624 | 16.588444 |
| 3 | 60 | 6.81 | 19.8 | 10.286 | 2.314 | 23.230528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.668 | 1 | 1.84666 / 23.78 | element 1, asphere |
| 2 | 10.968 | 0.5 | air |  |
| 3 | 11.047 | 3.8 | 1.51728 / 69.56 | element 2 |
| 4 | 44.421 | d4 | air |  |
| 5 | infinity | 6.3 | air | stop |
| 6 | -56.904 | 4.3 | 1.72916 / 54.68 | element 3 |
| 7 | -19.706 | d7 | air | asphere |
| 8 | -12.253 | 1.5 | 1.617 / 62.79 | element 4 |
| 9 | -73.96 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.3106E-06 | -1.3478E-09 | -2.8637E-10 | 0 |
| 7 | 0 | 5.6674E-05 | -1.054E-07 | -1.3935E-08 | 2.6816E-10 |
| 9 | 0 | -8.4157E-05 | 3.8696E-07 | -1.3958E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.87 | mm | 0.0435 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.59 | mm | 0.0664 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.23 | mm | 0.0929 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
