# Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87

- lens: US5808810A/example-5
- source: US5808810A
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.935
- f_number: 2.87 to 4.87
- half_field_deg: 31.45 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact rear focusing zoom lens system".
It has 6 elements and 2 aspheric surfaces. The focal length is 5.15 to 14.935 mm at f/2.87 to 4.87,
with a half field of 31.45 to 11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d13 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 31.45 | 1.5 | 9.97 | 7.59 | 1.2 | 3.795688 |
| 2 | 8.77 | 3.34 | 19.75 | 8.065 | 3.405 | 5.335 | 3.455 | 3.795999 |
| 3 | 14.935 | 4.87 | 11.9 | 10.27 | 1.2 | 1.2 | 7.59 | 3.795605 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.9603 | 2 | 1.48749 / 70.21 | element 1 |
| 2 | -146.8805 | d2 | air |  |
| 3 | -415.1791 | 0.8 | 1.60311 / 60.7 | element 2 |
| 4 | 4.51 | 1.8 | air |  |
| 5 | 16.8405 | 2.1 | 1.80518 / 25.43 | element 3 |
| 6 | 55.2922 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 5.9721 | 3.3 | 1.58913 / 61.18 | element 4, asphere |
| 9 | -46.838 | 0.15 | air |  |
| 10 | 13.2668 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 5.5478 | 1.1 | air |  |
| 12 | 22.5379 | 2.3 | 1.713 / 53.84 | element 6 |
| 13 | -14.4316 | d13 | air |  |
| 14 | infinity | 3.2222 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.7778 | 1.617 / 62.79 |  |
| 16 | infinity | 1.1111 | air |  |
| 17 | infinity | 0.8333 | 1.51633 / 64.15 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -5.7015E-04 | -2.2168E-05 | 2.1662E-06 | -2.4455E-07 | 5.5662E-09 |
| 8 | 0 | -6.057E-04 | -1.0427E-05 | -6.0355E-07 | 1.1678E-07 | -5.0114E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.77 | mm | 0.0351 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 14.935 | mm | 0.0597 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
