# Zoom lens, 9 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8432623B2/example-8
- source: US8432623B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 87.83 to 8.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 9 elements and 8 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 87.83 to 8.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 87.83 | 14.79 | 1.04 | 3.72 |
| 2 | 10.5 | 5.45 | 19.89 | 5.23 | 7.19 | 3.31 |
| 3 | 23.06 | 6 | 8.985 | 0.6 | 19.57 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.337 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.306 | 1.5 | air | asphere |
| 3 | 10.904 | 1.8 | 2.5 / 19.6 | element 2 |
| 4 | 18.125 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 5.116 | 1.5 | 1.85135 / 40.1 | element 3, asphere |
| 7 | 11.394 | 0.8 | 1.902 / 25.1 | element 4 |
| 8 | 7.4 | 0.3 | air | asphere |
| 9 | 7.61 | 1.07 | 2.00069 / 25.46 | element 5 |
| 10 | 3.9 | 1.8 | 1.497 / 81.54 | element 6 |
| 11 | -15.198 | 0.5 | air | asphere |
| 12 | infinity | d12 | air |  |
| 13 | -13.012 | 0.8 | 1.85 / 32.4 | element 7, asphere |
| 14 | 32.137 | 0.48 | air |  |
| 15 | 12.977 | 2.42 | 1.8044 / 39.59 | element 8 |
| 16 | -10.107 | d16 | air | asphere |
| 17 | -7 | 0.85 | 1.497 / 81.61 | element 9, asphere |
| 18 | -21.162 | 0.1 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | -2.32974E-06 | -4.19826E-10 | -6.64788E-08 |
| 2 | -1.139 | 3.53617E-04 | 5.77702E-06 | -2.02136E-07 | -6.64788E-08 |
| 6 | 0 | 5.42425E-07 | 3.28207E-05 | 1.17839E-06 | -6.64788E-08 |
| 8 | 0 | 9.21096E-04 | 1.24749E-04 | 5.68482E-06 | -6.64788E-08 |
| 11 | 0 | 5.71317E-04 | -1.5456E-04 | 1.62938E-05 | -6.64788E-08 |
| 13 | 0 | -1.04005E-04 | 4.87637E-06 | 8.2671E-07 | -6.64788E-08 |
| 16 | 0 | 1.5E-04 | -3E-06 | 4.54491E-06 | -2.68616E-07 |
| 17 | 0 | -6.95258E-04 | -1.67444E-04 | 4.54491E-06 | -2.68616E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
