# Zoom lens, 4 elements, 36.22 to 57.91 mm, f/5.8 to 8.28

- lens: US5325235A/example-4
- source: US5325235A
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 57.91
- f_number: 5.8 to 8.28
- half_field_deg: 30.8 to 20.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 36.22 to 57.91 mm at f/5.8 to 8.28, with a
half field of 30.8 to 20.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 5.8 | 30.805 | 3.9163 | 5.9849 | 18.31105 |
| 2 | 45.78 | 6.93 | 25.255 | 5.577 | 4.3242 | 26.556318 |
| 3 | 57.91 | 8.28 | 20.455 | 6.9698 | 2.9314 | 36.930731 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.41 | 1.909 | 1.43875 / 94.97 | element 1 |
| 2 | 15.121 | d2 | air |  |
| 3 | infinity | 2.011 | air | stop |
| 4 | -8.3204 | 1.058 | 1.7847 / 26.3 | element 2 |
| 5 | -24.159 | 0.67 | air |  |
| 6 | 23.0131 | 2.69 | 1.57309 / 42.57 | element 3 |
| 7 | -7.585 | d7 | air | asphere |
| 8 | -9.6181 | 1.739 | 1.51633 / 64.15 | element 4, asphere |
| 9 | 111.1176 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.675E-04 | 2.257E-06 | 4.6318E-08 | 6.0451E-10 |
| 8 | 0 | 2.8202E-04 | 1.8676E-06 | 2.3782E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.31 | mm | 0.0732 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 45.78 | mm | 0.183 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.56 | mm | 0.106 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 57.91 | mm | 0.232 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.93 | mm | 0.148 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
