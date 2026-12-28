# Zoom lens, 12 elements, 5.689 to 56.886 mm, f/3.14 to 5.94

- lens: US9063322B2/example-5
- source: US9063322B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.689 to 56.886
- f_number: 3.14 to 5.94
- half_field_deg: 35.1 to 4.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 4 aspheric surfaces. The focal length is 5.689 to 56.886 mm at f/3.14 to 5.94, with a
half field of 35.1 to 4.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.689 | 3.14 | 35.1 | 1 | 13.676 | 2.939 | 1 |
| 2 | 17.989 | 4.56 | 12.5 | 10.255 | 6.945 | 3.245 | 5.466 |
| 3 | 56.886 | 5.94 | 4.02 | 18.519 | 0.8 | 4.941 | 6.011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.86945 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 32.948799 | 3.5 | 1.5924 / 68.4 | element 2 |
| 3 | -68.211814 | 0.1 | air |  |
| 4 | 20.559494 | 2.5 | 1.5924 / 68.4 | element 3 |
| 5 | 56.240868 | d5 | air |  |
| 6 | -79.80588 | 0.6 | 1.816 / 46.57 | element 4 |
| 7 | 6.302445 | 2 | air |  |
| 8 | -34.357275 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 6.186877 | 2.2 | 1.84666 / 23.78 | element 6 |
| 10 | -142.743023 | d10 | air |  |
| 11 | 5.149811 | 2.2 | 1.51823 / 58.96 | element 7 |
| 12 | -8.212405 | 0.6 | 2.00069 / 25.46 | element 8 |
| 13 | -27.729317 | 0.2 | air |  |
| 14 | 19.570955 | 1 | 1.50957 / 56.36 | element 9, asphere |
| 15 | -10.367415 | 0.8 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 138.106936 | 1.6 | 1.50957 / 56.36 | element 10, asphere |
| 18 | -5.65798 | 0.4 | air | asphere |
| 19 | -3.311469 | 0.6 | 1.883 / 40.8 | element 11 |
| 20 | 5.778462 | 1.6 | 1.61293 / 36.96 | element 12 |
| 21 | -9.492001 | d21 | air |  |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | 2.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -3.8405E-03 | -1.3958E-04 | -7.6842E-06 | -4.932E-07 |
| 15 | 0 | -2.8694E-03 | -7.2667E-05 | -4.8401E-06 | -3.809E-07 |
| 17 | 0 | -2.9115E-03 | -5.0751E-04 | 2.5973E-04 | -4.5429E-05 |
| 18 | 0 | -5.269E-03 | -7.2145E-04 | 3.0111E-04 | -5.2736E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.689 | mm | 0.0228 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 17.989 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 56.886 | mm | 0.228 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
