# Zoom lens, 13 elements, 4.39 to 21.07 mm, f/1.36 to 2.29

- lens: US8976459B2/example-3
- source: US8976459B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.39 to 21.07
- f_number: 1.36 to 2.29
- half_field_deg: 42.31 to 10.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.39 to 21.07 mm at f/1.36 to
2.29, with a half field of 42.31 to 10.26 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 1.36 | 42.315 | 0.3 | 17 | 1.61 | 5.24 |
| 2 | 9.61 | 1.78 | 22.395 | 6.14 | 5.2 | 4.86 | 7.37 |
| 3 | 21.07 | 2.29 | 10.255 | 15 | 1.13 | 13.36 | 6.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.919 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20 | 4.24 | 1.7725 / 49.6 | element 2 |
| 3 | 179.565 | d3 | air |  |
| 4 | 105.653 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 6.403 | 4.32 | air |  |
| 6 | -23.75 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 43.631 | 0.6 | air | asphere |
| 8 | -48.825 | 1.24 | 1.94595 / 17.98 | element 5 |
| 9 | -25.872 | 0.1 | air |  |
| 10 | 26.14 | 1.15 | 1.94595 / 17.98 | element 6 |
| 11 | 75.727 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 8.636 | 2.47 | 1.85135 / 40.1 | element 7, asphere |
| 14 | -317.607 | 0.3 | air | asphere |
| 15 | 9.833 | 0.48 | 2.00069 / 25.46 | element 8 |
| 16 | 6.76 | 0.4 | 1.92286 / 18.9 | element 9 |
| 17 | 6.356 | 2.63 | air |  |
| 18 | -42.216 | 0.4 | 1.8081 / 22.76 | element 10 |
| 19 | 10.044 | 1.86 | 1.59201 / 67.02 | element 11 |
| 20 | -18.46 | 0.37 | air |  |
| 21 | -18.83 | 1.12 | 1.8061 / 40.92 | element 12 |
| 22 | -11.933 | d22 | air | asphere |
| 23 | 10.575 | 2.97 | 1.497 / 81.54 | element 13, asphere |
| 24 | 70 | d24 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.19427E-04 | -1.16157E-05 | 4.01539E-07 | -8.23559E-09 |
| 7 | 0 | -6.50094E-05 | -9.25392E-06 | 2.05789E-07 | -4.87518E-09 |
| 13 | 0 | -1.15414E-04 | 6.29834E-07 | -4.11279E-08 | 1.80602E-09 |
| 14 | 0 | 1.74009E-04 | -5.35941E-07 | 6.50009E-08 | 0 |
| 22 | 0 | -2.75896E-05 | 5.94155E-07 | -2.17593E-08 | 0 |
| 23 | 0 | -4.81549E-05 | 9.02919E-08 | -5.56984E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.61 | mm | 0.0384 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.07 | mm | 0.0843 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
