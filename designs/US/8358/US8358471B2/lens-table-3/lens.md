# Zoom lens, 8 elements, 5.76 to 38.02 mm, f/3.56 to 5.87

- lens: US8358471B2/lens-table-3
- source: US8358471B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.76 to 38.02
- f_number: 3.56 to 5.87
- half_field_deg: 34.78 to 6.005
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and image pickup device
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 5.76 to 38.02 mm
at f/3.56 to 5.87, with a half field of 34.78 to 6.005 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.76 | 3.56 | 34.78 | 0.9 | 13.51 | 5.51 | 2.07 | 0.433369 |
| 2 | 14.8 | 4.68 | 15.125 | 7.07 | 4.91 | 7.57 | 4.59 | 0.431884 |
| 3 | 38.02 | 5.87 | 6.005 | 15.1 | 0.8 | 13.59 | 2 | 0.368655 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.107 | 0.6 | 2.00178 / 19.3 | element 1 |
| 2 | 13.559 | 2.55 | 1.91082 / 35.3 | element 2 |
| 3 | 288.604 | d3 | air |  |
| 4 | -26.112 | 0.72 | 1.8047 / 40.9 | element 3, asphere |
| 5 | 4.823 | 0.98 | air | asphere |
| 6 | 6.421 | 1.35 | 1.94595 / 18 | element 4 |
| 7 | 10.716 | d7 | air |  |
| 8 | 4.587 | 1.33 | 1.58913 / 61 | element 5, asphere |
| 9 | -17.078 | 0.1 | air | asphere |
| 10 | 4.857 | 1.18 | 1.6935 / 53.3 | element 6 |
| 11 | -49.94 | 0.4 | 1.8061 / 33.3 | element 7 |
| 12 | 2.906 | d12 | air |  |
| 13 | 11.831 | 1.8 | 1.5147 / 63.8 | element 8, asphere |
| 14 | -90.066 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 15.0762 | 1.99891E-05 | 1.8871E-05 | -4.93356E-07 | 5.79296E-09 |
| 5 | -1.71473 | 1.43908E-03 | -8.73554E-06 | 3.25128E-06 | -9.9037E-08 |
| 8 | -0.972646 | 2.85067E-04 | -5.09863E-05 | 0 | 0 |
| 9 | 0 | 3.75261E-04 | -5.47427E-05 | 0 | 0 |
| 13 | 0 | -9.41271E-04 | 9.58343E-05 | -7.29861E-06 | 1.39391E-07 |
| 14 | 0 | -1.59807E-03 | 1.40543E-04 | -1.0186E-05 | 2.05191E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.76 | mm | 0.023 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 14.8 | mm | 0.0592 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 38.02 | mm | 0.152 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
