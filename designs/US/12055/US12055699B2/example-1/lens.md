# Zoom lens, 16 elements, 72.118 to 291.358 mm, f/4.11 to 5.76

- lens: US12055699B2/example-1
- source: US12055699B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.118 to 291.358
- f_number: 4.11 to 5.76
- half_field_deg: 10.9 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 2 aspheric surfaces. The focal length is 72.118 to 291.358 mm at f/4.11 to 5.76, with a
half field of 10.9 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.118 | 4.11 | 10.9 | 0.999 | 13.319 | 3.875 | 12.94 | 2.835 |
| 2 | 144.236 | 4.62 | 5.5 | 38.238 | 6.72 | 13.038 | 10.585 | 8.681 |
| 3 | 291.358 | 5.76 | 2.8 | 57.009 | 2.224 | 16.268 | 3.046 | 37.443 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.29219 | 2 | 1.91082 / 35.25 | element 1 |
| 2 | 92.611 | 6.29 | 1.48749 / 70.42 | element 2 |
| 3 | -348.39649 | 0.1 | air |  |
| 4 | 72.85426 | 5.25 | 1.497 / 81.59 | element 3 |
| 5 | 401.19231 | d5 | air |  |
| 6 | 61.7521 | 3.47 | 1.48749 / 70.39 | element 4 |
| 7 | infinity | 14.951 | air |  |
| 8 | infinity | 1.01 | 1.7859 / 44.17 | element 5 |
| 9 | 15.633 | 3.16 | 1.92286 / 20.89 | element 6 |
| 10 | 26.73519 | 2.931 | air |  |
| 11 | -31.18271 | 1 | 1.91082 / 35.25 | element 7 |
| 12 | -221.1409 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 20.3805 | 4.15 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 211.70314 | 8.09 | air | asphere |
| 16 | 199.40281 | 1 | 1.83481 / 42.73 | element 9 |
| 17 | 16.508 | 5.48 | 1.497 / 81.61 | element 10 |
| 18 | -32.80289 | d18 | air |  |
| 19 | 32.74333 | 2.58 | 1.83481 / 42.73 | element 11 |
| 20 | infinity | 1.567 | air |  |
| 21 | -23.09227 | 1.43 | 1.7847 / 26.27 | element 12 |
| 22 | 71.407 | 3.75 | 1.738 / 32.33 | element 13 |
| 23 | -23.27688 | d23 | air |  |
| 24 | -92.91465 | 2.38 | 1.92119 / 23.96 | element 14 |
| 25 | -26.32 | 1.01 | 1.788 / 47.52 | element 15 |
| 26 | 26.32 | d26 | air |  |
| 27 | -109.91337 | 3.19 | 1.58144 / 40.75 | element 16 |
| 28 | -38.02918 | 26.31 | air |  |
| 29 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 30 | infinity | 1.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -5.7977453E-06 | 1.9069508E-07 | -1.3138935E-07 | 3.3398108E-08 | -3.2768E-09 | 7.9633108E-11 | 5.24288E-12 |
| 15 | 0 | 7.0429674E-06 | -1.6063152E-07 | -6.4035922E-09 | 1.7295082E-08 | -2.4892221E-09 | 9.8110299E-11 | 3.7353005E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.118 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 144.236 | mm | 0.577 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 291.358 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
