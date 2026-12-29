# Zoom lens, 4 elements, 36.22 to 57.89 mm, f/5.79 to 8.28

- lens: US5325235A/example-2
- source: US5325235A
- example: Example 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 57.89
- f_number: 5.79 to 8.28
- half_field_deg: 30.81 to 20.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 36.22 to 57.89 mm at f/5.79 to 8.28, with a
half field of 30.81 to 20.46 degrees. The table gives 3 positions.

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
| 1 | 36.22 | 5.79 | 30.81 | 3.9163 | 12.2975 | 13.60836 |
| 2 | 45.78 | 6.93 | 25.26 | 7.033 | 9.1808 | 21.92371 |
| 3 | 57.89 | 8.28 | 20.46 | 9.7085 | 6.5053 | 32.290228 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.7195 | 1.909 | 1.43875 / 94.97 | element 1 |
| 2 | 22.8635 | d2 | air |  |
| 3 | infinity | 2.011 | air | stop |
| 4 | -8.5139 | 1.058 | 1.7847 / 26.3 | element 2 |
| 5 | -20.9242 | 0.8 | air |  |
| 6 | 45.7467 | 2.704 | 1.57309 / 42.57 | element 3 |
| 7 | -8.7756 | d7 | air | asphere |
| 8 | -13.1353 | 1.799 | 1.56873 / 63.16 | element 4, asphere |
| 9 | -214.1752 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.9078E-04 | 1.6506E-06 | 4.6318E-08 | 6.0451E-10 |
| 8 | 0 | 7.4661E-05 | 1.8561E-07 | 8.3045E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.61 | mm | 0.0544 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 45.78 | mm | 0.183 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.92 | mm | 0.0877 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 57.89 | mm | 0.232 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.29 | mm | 0.129 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
