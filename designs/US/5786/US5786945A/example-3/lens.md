# Zoom lens, 5 elements, 38.86 to 69.61 mm, f/6.18 to 11.07

- lens: US5786945A/example-3
- source: US5786945A
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.86 to 69.61
- f_number: 6.18 to 11.07
- half_field_deg: 28.42 to 17.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 38.86 to 69.61 mm at f/6.18 to 11.07, with a half field of
28.42 to 17.27 degrees. The table gives 3 positions.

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
| 1 | 38.86 | 6.18 | 28.42 | 12.059 | 6.650873 |
| 2 | 51.49 | 8.19 | 22.6 | 6.131 | 19.87542 |
| 3 | 69.61 | 11.07 | 17.27 | 1.386 | 38.838875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3766 | 2.2185 | 1.49241 / 57.66 | element 1 |
| 2 | 29.1989 | 1.2813 | air |  |
| 3 | 47.7565 | 1.4521 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 17.2215 | 6.0409 | air |  |
| 5 | 62.9062 | 5.0107 | 1.51633 / 64.15 | element 3 |
| 6 | -15.5682 | 0.6683 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -74.6094 | 3.2627 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -87.7749 | 7.6275 | air |  |
| 10 | -10.6889 | 1.9893 | 1.49241 / 57.66 | element 5 |
| 11 | -33.2819 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.1095E-05 | -3.9148E-07 | 2.2338E-09 | -1.6434E-11 |
| 8 | 0 | 4.6674E-05 | 3.3916E-07 | -1.9893E-09 | 2.3819E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.86 | mm | 0.155 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.65 | mm | 0.0266 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 51.49 | mm | 0.206 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.874 | mm | 0.0795 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 69.61 | mm | 0.278 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.84 | mm | 0.155 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
