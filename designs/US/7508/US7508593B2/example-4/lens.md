# Zoom lens, 12 elements, 6.45 to 49.02 mm, f/3.57 to 5.02

- lens: US7508593B2/example-4
- source: US7508593B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 49.02
- f_number: 3.57 to 5.02
- half_field_deg: 30.255 to 4.125
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 12 elements
and 5 aspheric surfaces. The focal length is 6.45 to 49.02 mm at f/3.57 to 5.02. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d8 | d12 | d17 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.57 | 30.255 | 0.6 | 11.01 | 16.12 | 3.87 | 10.45 |
| 2 | 17.83 | 3.9 | 11.14 | 7.23 | 4.38 | 8.76 | 11.84 | 9.75 |
| 3 | 49.02 | 5.02 | 4.125 | 11.11 | 0.5 | 0.5 | 26.91 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -334.712 | 1.25 | 1.92286 / 20.88 | element 1 |
| 2 | 25.04 | 1.67 | air |  |
| 3 | infinity | 17 | 1.801 / 34.97 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 45.567 | 1.93 | 1.6968 / 55.53 | element 2 |
| 6 | -159.676 | 0.2 | air |  |
| 7 | 20.345 | 3.17 | 1.6935 / 53.21 | element 3 |
| 8 | -69.44 | d8 | air | asphere |
| 9 | -38.592 | 1 | 1.8061 / 40.92 | element 4 |
| 10 | 7.322 | 0.99 | air | asphere |
| 11 | 17.008 | 1.25 | 1.92286 / 20.88 | element 5 |
| 12 | 29.148 | d12 | air |  |
| 13 | 21.63 | 1.89 | 1.92286 / 20.88 | element 6 |
| 14 | -70.785 | 0.5 | air |  |
| 15 | infinity | 0.89 | air | stop |
| 16 | -22.691 | 0.69 | 1.8061 / 40.92 | element 7 |
| 17 | 55.271 | d17 | air |  |
| 18 | 10.316 | 4.16 | 1.497 / 81.54 | element 8, asphere |
| 19 | -15.372 | 0.2 | air | asphere |
| 20 | 27.419 | 3.35 | 1.6968 / 55.53 | element 9 |
| 21 | -12.324 | 0.68 | 1.801 / 34.97 | element 10 |
| 22 | 14.345 | d22 | air |  |
| 23 | 60.838 | 0.63 | 1.801 / 34.97 | element 11 |
| 24 | 8.388 | 3.68 | 1.58913 / 61.28 | element 12 |
| 25 | -19.868 | d25 | air | asphere |
| 26 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.59778E-05 | -6.40827E-08 | 1.37084E-10 | 2.21666E-13 |
| 10 | 0 | -4.13584E-04 | -2.54841E-06 | -3.58568E-08 | -8.87672E-10 |
| 18 | 0 | -1.40758E-04 | 4.31176E-06 | -2.62736E-07 | 6.18635E-09 |
| 19 | 0 | 1.21974E-04 | 5.77621E-06 | -3.587E-07 | 8.62355E-09 |
| 25 | 0 | 1.08737E-04 | -3.40246E-06 | 2.93721E-07 | -8.94187E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 17.83 | mm | 0.0713 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 49.02 | mm | 0.196 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
