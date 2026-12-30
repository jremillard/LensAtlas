# Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.8 to 5

- lens: US7432974B2/example-g
- source: US7432974B2
- example: Example G, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2.8 to 5
- half_field_deg: 29 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup device and image pickup optical
system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.5 to 12.9 mm at f/2.8 to
5, with a half field of 29 to 10.95 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 4.5 | 2.8 | 29 | 11.0529 | 3 |
| 2 | 8.7 | 3.9 | 16 | 3.99 | 7.7712 |
| 3 | 12.9 | 5 | 10.95 | 1.5 | 12.5423 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.905 | 1 | 1.79952 / 42.22 | element 1 |
| 2 | 5.4876 | 1.9041 | air |  |
| 3 | 133.8501 | 0.9 | 1.79952 / 42.22 | element 2 |
| 4 | 12.643 | 0.2 | air |  |
| 5 | 7.5698 | 1.5775 | 1.84666 / 23.78 | element 3 |
| 6 | 19.3947 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 11.9178 | 1.6467 | 1.58913 / 61.14 | element 4, asphere |
| 9 | -11.0083 | 0.3 | air |  |
| 10 | 3.5308 | 1.5734 | 1.72916 / 54.68 | element 5 |
| 11 | 7.2012 | 0.5 | 1.80518 / 25.42 | element 6 |
| 12 | 2.5388 | d12 | air |  |
| 13 | -24.9058 | 2.0739 | 1.58913 / 61.14 | element 7 |
| 14 | -5.976 | 0.5 | air | asphere |
| 15 | infinity | 0.8 | 1.51633 / 61.14 |  |
| 16 | infinity | 1.8 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -6.2411E-04 | -8.9699E-07 | -2.7168E-08 | 5.6463E-09 |
| 14 | 0 | 1.3371E-03 | -3.085E-05 | 1.0398E-09 | 1.5028E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example G in text.md |
| f_2 | focal length | position 2 | 8.7 | mm | 0.051 | printed | lens table of Example G in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | lens table of Example G in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
