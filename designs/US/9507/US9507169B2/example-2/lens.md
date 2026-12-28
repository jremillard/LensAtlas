# Zoom lens, 16 elements, 18.37 to 102.85 mm, f/4.08 to 5.77

- lens: US9507169B2/example-2
- source: US9507169B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.37 to 102.85
- f_number: 4.08 to 5.77
- half_field_deg: 39.29 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 16
elements and 5 aspheric surfaces. The focal length is 18.37 to 102.85 mm at f/4.08 to 5.77, with a
half field of 39.29 to 7.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.37 | 4.08 | 39.29 | 0.995 | 16.8 | 1.996 | 7.189 | 12.148 |
| 2 | 43.54 | 5.35 | 17.73 | 14.956 | 6.661 | 3.728 | 5.457 | 22.737 |
| 3 | 102.85 | 5.77 | 7.6 | 31.514 | 1.5 | 1.993 | 7.193 | 33.319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.627 | 1 | 1.9229 / 20.88 | element 1 |
| 2 | 58.712 | 3.142 | 1.6968 / 55.46 | element 2 |
| 3 | 313.996 | 0.2 | air |  |
| 4 | 46.877 | 3.112 | 1.7433 / 49.22 | element 3 |
| 5 | 199.423 | d5 | air |  |
| 6 | 42.203 | 0.2 | 1.5146 / 49.96 | element 4, asphere |
| 7 | 47.968 | 0.7 | 1.9108 / 35.25 | element 5 |
| 8 | 13.443 | 4.328 | air |  |
| 9 | -38.568 | 0.7 | 1.9108 / 35.25 | element 6 |
| 10 | 24.347 | 0.2 | air |  |
| 11 | 19.803 | 4.134 | 1.9229 / 20.88 | element 7 |
| 12 | -29.52 | 0.952 | air |  |
| 13 | -18.035 | 0.699 | 1.9108 / 35.25 | element 8 |
| 14 | -74.883 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 13.269 | 6.558 | 1.497 / 81.61 | element 9 |
| 17 | -13.088 | 0.7 | 1.9108 / 35.25 | element 10 |
| 18 | -510.94 | 0.5 | air |  |
| 19 | 25.182 | 2.27 | 1.4971 / 81.56 | element 11, asphere |
| 20 | -74.197 | 0.819 | air | asphere |
| 21 | 88.167 | 5.523 | 1.6226 / 58.16 | element 12, asphere |
| 22 | -15.692 | d22 | air | asphere |
| 23 | 98.558 | 1.813 | 1.9537 / 32.32 | element 13 |
| 24 | -39.364 | 0.7 | 1.6968 / 55.46 | element 14 |
| 25 | 21.526 | d25 | air |  |
| 26 | -12.098 | 0.7 | 1.881 / 40.14 | element 15 |
| 27 | -30.336 | 0.197 | air |  |
| 28 | 197.89 | 1.329 | 1.618 / 63.4 | element 16 |
| 29 | infinity | d29 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.4602E-05 | 4.6684E-09 | -2.5158E-10 | 4.1103E-12 |
| 19 | 0 | -9.4353E-06 | -4.3725E-07 | 1.9649E-08 | -1.5835E-10 |
| 20 | 0 | 3.5643E-05 | -8.9345E-07 | 3.0472E-08 | -2.4468E-10 |
| 21 | 0 | -9.3916E-05 | -1.6034E-07 | -3.564E-09 | 1.2227E-10 |
| 22 | 0 | 2.1261E-05 | 2.768E-07 | -1.0559E-08 | 1.6059E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.37 | mm | 0.0735 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 43.54 | mm | 0.174 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 102.85 | mm | 0.411 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
