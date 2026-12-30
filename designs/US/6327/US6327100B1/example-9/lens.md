# Zoom lens, 9 elements, 39 to 150.4 mm, f/4.39 to 13.6

- lens: US6327100B1/example-9
- source: US6327100B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 150.4
- f_number: 4.39 to 13.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 8
aspheric surfaces. The focal length is 39 to 150.4 mm at f/4.39 to 13.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.39 | not given | 3.5 | 8.63073 | 7.190206 |
| 2 | 76.1 | 7.54 | not given | 8.74979 | 4.19708 | 29.109404 |
| 3 | 150.4 | 13.6 | not given | 11.94833 | 1.5 | 72.197446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0037 | 2.95 | 1.50811 / 72 | element 1, asphere |
| 2 | -33.0052 | 0.8 | 1.70076 / 56.13 | element 2 |
| 3 | 40.7995 | d3 | air |  |
| 4 | infinity | 1 | air | stop |
| 5 | -22.95 | 0.9 | 1.69317 / 46.12 | element 3, asphere |
| 6 | 177.1484 | 0.2 | air |  |
| 7 | 26.7782 | 1.8013 | 1.84666 / 23.9 | element 4, asphere |
| 8 | -71.1578 | 0.4 | air | asphere |
| 9 | 65.9232 | 1.05 | 1.8395 / 25.37 | element 5 |
| 10 | 13.1937 | 4.6403 | 1.49974 / 79.8 | element 6 |
| 11 | -11.7339 | d11 | air | asphere |
| 12 | -10.8109 | 1 | 1.74349 / 52.6 | element 7, asphere |
| 13 | -42.9282 | 0.95 | air |  |
| 14 | -28.1164 | 4.541 | 1.84065 / 25.12 | element 8, asphere |
| 15 | -14.6344 | 0.7777 | air |  |
| 16 | -12.0553 | 1.35 | 1.63957 / 60.71 | element 9, asphere |
| 17 | -77.1672 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.6099E-06 | 1.1216E-07 | -1.2384E-10 | 2.3047E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 7 | 0 | -2.2073E-04 | -1.4306E-05 | 2.9491E-07 | -1.8124E-08 |
| 8 | 0 | -2.0275E-04 | -1.2809E-05 | 1.1998E-07 | -9.0718E-09 |
| 11 | 0 | 1.2921E-04 | 5.2904E-07 | 6.1501E-08 | -8.1376E-10 |
| 12 | 0 | 2.0154E-04 | -1.4695E-06 | 4.023E-08 | -3.9527E-10 |
| 14 | 0 | -6.0168E-05 | 1.1649E-06 | -2.1082E-08 | 1.2439E-10 |
| 16 | 0 | 1.437E-05 | 1.5096E-07 | 6.4638E-10 | 3.73E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 76.1 | mm | 0.304 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 150.4 | mm | 0.602 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.19 | mm | 0.0288 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.1 | mm | 0.116 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.16 | mm | 0.289 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
