# Zoom lens, 11 elements, 32.972 to 80.123 mm, f/4.64 to 6.82

- lens: US11966030B2/example-5
- source: US11966030B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.972 to 80.123
- f_number: 4.64 to 6.82
- half_field_deg: 43.9 to 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 11
elements and 2 aspheric surfaces. The focal length is 32.972 to 80.123 mm at f/4.64 to 6.82, with a
half field of 43.9 to 18.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 32.972 | 4.64 | 43.9 | 26.579 | 3.26 | 2.471 |
| 2 | 51.398 | 4.96 | 28.6 | 10.203 | 5.351 | 13.552 |
| 3 | 80.123 | 6.82 | 18.8 | 1.567 | 6.132 | 35.647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.76613 | 1.15 | 1.95375 / 32.32 | element 1 |
| 2 | 30.82121 | 3.192 | air |  |
| 3 | 68.91678 | 1 | 1.58313 / 59.46 | element 2 |
| 4 | 23.31262 | 6.127 | air |  |
| 5 | infinity | 0.96 | 1.48749 / 70.39 | element 3 |
| 6 | 24.28656 | 6.175 | 1.91082 / 35.25 | element 4 |
| 7 | 199.51444 | d7 | air |  |
| 8 | 16.68949 | 4.957 | 1.497 / 81.61 | element 5 |
| 9 | -46.07 | 0.1 | air |  |
| 10 | -38.36541 | 2.192 | 1.5866 / 59.01 | element 6, asphere |
| 11 | -64.49761 | 3.002 | air | asphere |
| 12 | infinity | 3.003 | air | stop |
| 13 | -55.10725 | 0.85 | 1.67003 / 47.2 | element 7 |
| 14 | 17.65797 | 5.649 | 1.497 / 81.61 | element 8 |
| 15 | -17.65797 | d15 | air |  |
| 16 | 42.35716 | 0.85 | 1.72916 / 54.67 | element 9 |
| 17 | 27.14128 | 12.5 | air |  |
| 18 | -18.97503 | 0.85 | 1.91082 / 35.25 | element 10 |
| 19 | -32.6769 | d19 | air |  |
| 20 | infinity | 6.236 | 1.92119 / 23.96 | element 11 |
| 21 | -127.881 | 18.775 | air |  |
| 22 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 8.4920932E-05 | -1.764748E-07 | 1.6500597E-07 | 6.9139011E-08 | -2.3300086E-08 | 1.9163258E-09 | -5.5644267E-11 |
| 11 | 0 | 1.4039088E-04 | -1.8591463E-06 | 1.1655413E-06 | -1.2697382E-07 | 2.3071068E-09 | 4.0206908E-10 | -2.62144E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.972 | mm | 0.132 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.78 | mm | 0.0871 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 51.398 | mm | 0.206 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.78 | mm | 0.0871 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 80.123 | mm | 0.32 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 21.78 | mm | 0.0871 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
