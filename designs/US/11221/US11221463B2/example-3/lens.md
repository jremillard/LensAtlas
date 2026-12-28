# Zoom lens, 14 elements, 8.16 to 24.51 mm, f/4.08

- lens: US11221463B2/example-3
- source: US11221463B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 24.51
- f_number: 4.08
- half_field_deg: 57.81 to 24.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 8 aspheric surfaces. The focal length is 8.16 to 24.51 mm at f/4.08,
with a half field of 57.81 to 24.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 57.81 | 25.82 | 25.29 | 1 |
| 2 | 14.14 | 4.08 | 39.64 | 9.46 | 14.84 | 15.23 |
| 3 | 24.51 | 4.08 | 24.955 | 2.74 | 5.89 | 38.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.184 | 2 | 1.816 / 46.62 | element 1 |
| 2 | 24.522 | 2.21 | air |  |
| 3 | 26.943 | 2.06 | 1.6968 / 55.46 | element 2, asphere |
| 4 | 14.294 | 10.84 | air | asphere |
| 5 | 98.157 | 2.06 | 1.437 / 95.1 | element 3 |
| 6 | 26.568 | 8.58 | air |  |
| 7 | -28.232 | 0.96 | 1.437 / 95.1 | element 4 |
| 8 | 524.943 | 3.97 | 2.0033 / 28.27 | element 5 |
| 9 | -72.271 | d9 | air |  |
| 10 | 19.531 | 2.13 | 1.55332 / 71.68 | element 6, asphere |
| 11 | 26.837 | d11 | air | asphere |
| 12 | infinity | 1.3 | air | stop |
| 13 | 15.329 | 6.61 | 1.497 / 81.54 | element 7, asphere |
| 14 | -97.721 | 3.98 | air | asphere |
| 15 | 18.982 | 1.91 | 1.437 / 95.1 | element 8 |
| 16 | 256.693 | 1 | 1.816 / 46.62 | element 9 |
| 17 | 17.092 | 0.96 | air |  |
| 18 | 39.264 | 4.05 | 1.497 / 81.61 | element 10 |
| 19 | -9.544 | 0.9 | 1.816 / 46.62 | element 11 |
| 20 | 22.887 | 3 | 1.54072 / 47.23 | element 12 |
| 21 | -14.758 | d21 | air |  |
| 22 | 34.698 | 4.8 | 1.4971 / 81.56 | element 13, asphere |
| 23 | -224.249 | 1.87 | air | asphere |
| 24 | -28.924 | 1.5 | 2.001 / 29.13 | element 14 |
| 25 | -36.179 | 15.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.2818E-06 | -1.90319E-09 | 0 |
| 4 | -0.913 | -8.67631E-06 | -9.78077E-09 | 0 |
| 10 | 0 | -1.5019E-05 | -2.02268E-08 | 0 |
| 11 | 0 | -4.83256E-06 | 1.48086E-08 | 0 |
| 13 | 0 | -9.32952E-06 | 2.52688E-08 | -1.96681E-10 |
| 14 | 0 | 1.94094E-05 | -1.35639E-08 | -5.15177E-10 |
| 22 | 0 | 9.53741E-07 | -8.54316E-09 | 0 |
| 23 | 0 | -2.3545E-06 | -5.04363E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.81 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.14 | mm | 0.0566 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 24.51 | mm | 0.098 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
