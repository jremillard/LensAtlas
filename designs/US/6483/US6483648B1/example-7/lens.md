# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.81 to 4.5

- lens: US6483648B1/example-7
- source: US6483648B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.81 to 4.5
- half_field_deg: 37.05 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.81 to 4.5, with a half field of
37.05 to 4.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.807 | 37.05 | 1.2 | 23.4 | 2.547 | 21.178 | 32.153129 |
| 2 | 45.5 | 4.059 | 12.4 | 21.539 | 8.505 | 11.478 | 14.365 | 44.634333 |
| 3 | 140.5 | 4.499 | 4.05 | 33.781 | 1.122 | 38.777 | 1.9 | 42.877517 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.102 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 47.111 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -447.391 | 0.968 | air |  |
| 4 | 38.258 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 149.662 | d5 | air |  |
| 6 | -310.882 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 16.872 | 6.042 | air |  |
| 8 | -26.266 | 0.85 | 1.801 / 34.97 | element 5, asphere |
| 9 | 28.453 | 5.678 | 1.84666 / 23.78 | element 6 |
| 10 | -13.008 | 0.85 | 1.801 / 34.97 | element 7 |
| 11 | 134.521 | d11 | air |  |
| 12 | infinity | 0.85 | air | stop |
| 13 | 20.478 | 3.75 | 1.497 / 81.54 | element 8, asphere |
| 14 | -28.953 | d14 | air |  |
| 15 | -50.5 | 0.85 | 1.755 / 52.32 | element 9 |
| 16 | 150.427 | d16 | air |  |
| 17 | 32.214 | 6.185 | 1.48749 / 70.23 | element 10 |
| 18 | -27.079 | 0.7 | 1.76182 / 26.52 | element 11 |
| 19 | -174.172 | 1.495 | air |  |
| 20 | 46.901 | 3.139 | 1.603 / 65.44 | element 12, asphere |
| 21 | -100.331 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.7938E-05 | -3.233E-08 | 1.9137E-10 | 0 |
| 8 | 0 | -3.5625E-05 | -1.4933E-07 | -7.6603E-10 | 1.1474E-11 |
| 13 | 0 | -2.7661E-05 | -4.5255E-08 | 3.6206E-10 | -3.3238E-12 |
| 20 | 0 | 5.8681E-06 | -1.8134E-08 | 3.3269E-11 | 1.7867E-14 |
| 21 | 0 | 1.9918E-05 | -2.1955E-08 | 2.9455E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.153 | mm | 0.129 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.633 | mm | 0.179 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.874 | mm | 0.171 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
