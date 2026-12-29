# Zoom lens, 7 elements, 28.893 to 96.8 mm, f/4.96 to 12.4

- lens: US6906869B2/example-6
- source: US6906869B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.893 to 96.8
- f_number: 4.96 to 12.4
- half_field_deg: 37.55 to 12.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera comprising the
same". It has 7 elements and 3 aspheric surfaces. The focal length is 28.893 to 96.8 mm at f/4.96 to
12.4, with a half field of 37.55 to 12.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 28.893 | 4.96 | 37.545 | 12.14 | 7.513189 |
| 2 | 53.089 | 7.8 | 22.495 | 5.5 | 30.897119 |
| 3 | 96.8 | 12.4 | 12.685 | 1.92 | 73.07238 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.942 | 1.5 | 1.804 / 46.57 | element 1 |
| 2 | 10.774 | 4.01 | 1.72342 / 37.95 | element 2 |
| 3 | -16635.07 | 0.3 | air |  |
| 4 | 13.182 | 1.5 | 1.72151 / 29.23 | element 3 |
| 5 | 8.549 | 4.32 | 1.48749 / 70.23 | element 4 |
| 6 | -801.844 | 1.68 | air |  |
| 7 | 21.885 | 3.2 | 1.58313 / 59.38 | element 5, asphere |
| 8 | -20.473 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -42 | 2.3 | 1.58423 / 30.5 | element 6, asphere |
| 11 | -24.113 | 5.22 | air |  |
| 12 | -10.325 | 1.5 | 1.713 / 53.87 | element 7 |
| 13 | -116.271 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -8.02446E-05 | 8.17849E-08 | -3.05497E-09 | -8.4569E-10 |
| 8 | 0 | 1.76606E-06 | 1.97215E-07 | -2.40647E-08 | -3.95332E-10 |
| 10 | -26.024 | 6.31504E-06 | 3.72531E-08 | 5.03778E-09 | 2.01988E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.893 | mm | 0.116 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.53 | mm | 0.0301 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 53.089 | mm | 0.212 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.96 | mm | 0.124 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 96.8 | mm | 0.387 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.27 | mm | 0.293 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
