# Zoom lens, 14 elements, 14.42 to 68.25 mm, f/2.85 to 5.03

- lens: US7649693B2/table-4
- source: US7649693B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 68.25
- f_number: 2.85 to 5.03
- half_field_deg: 45.73 to 11.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pick-up apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 14.42 to 68.25 mm at f/2.85 to 5.03, with a
half field of 45.73 to 11.79 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.42 | 2.85 | 45.73 | 1.2 | 38.353 | 17.025 | 7.062 | 5 |
| 2 | 31.37 | 3.65 | 24.45 | 27.771 | 14.834 | 15.273 | 11.76 | 16.739 |
| 3 | 68.25 | 5.03 | 11.79 | 51.41 | 1.5 | 9.161 | 24.506 | 27.064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.571 | 5.274 | 1.4875 / 70.441 | element 1 |
| 2 | 335.075 | d2 | air |  |
| 3 | 92.312 | 0.3 | 1.5273 / 42.315 | element 2, asphere |
| 4 | 56.834 | 1.8 | 1.8350 / 42.984 | element 3 |
| 5 | 17.052 | 9.817 | air |  |
| 6 | -88.533 | 1.2 | 1.8350 / 42.984 | element 4 |
| 7 | 39.682 | 2.614 | air |  |
| 8 | 60.327 | 3.853 | 1.9229 / 20.884 | element 5 |
| 9 | -82.616 | 1.214 | air |  |
| 10 | -49.685 | 1.2 | 1.7292 / 54.674 | element 6 |
| 11 | -169.164 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 23.533 | 4.514 | 1.5831 / 59.460 | element 7, asphere |
| 14 | -43.767 | 0.279 | air | asphere |
| 15 | 22.946 | 4.838 | 1.4970 / 81.608 | element 8 |
| 16 | -119.965 | 1 | 1.8340 / 37.345 | element 9 |
| 17 | 19.175 | d17 | air |  |
| 18 | 19.524 | 7.171 | 1.4875 / 70.441 | element 10, asphere |
| 19 | -27.555 | 0.3 | air | asphere |
| 20 | -94.179 | 1.2 | 1.8350 / 42.984 | element 11 |
| 21 | 18.000 | 6.086 | 1.4875 / 70.441 | element 12 |
| 22 | -48.007 | d22 | air |  |
| 23 | -18.094 | 1.2 | 1.8042 / 46.503 | element 13 |
| 24 | -236.068 | 0.5 | air |  |
| 25 | 37.222 | 3.5 | 1.8467 / 23.785 | element 14, asphere |
| 26 | -315.162 | d26 | air |  |
| 27 | infinity | 2 | 1.5168 / 64.198 | prism, filter or cover glass |
| 28 | infinity | 2 | 1.5523 / 63.424 | prism, filter or cover glass |
| 29 | infinity | 1 | air |  |
| 30 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.213E-05 | -1.781E-08 | 2.95E-11 | -2.34E-14 |
| 13 | 0 | -1.187E-05 | 2.76E-09 | -6.87E-11 | 2.13E-13 |
| 14 | 0 | 5.237E-06 | 6.974E-09 | -7.76E-12 | 0 |
| 18 | 0 | -1.161E-05 | -3.59E-08 | 3.16E-11 | -3.2E-13 |
| 19 | 0 | 1.105E-05 | 3.13E-09 | 1.89E-11 | 0 |
| 25 | 0 | -1.16E-05 | 2.1E-08 | -8.05E-11 | 3.29E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0384 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 31.37 | mm | 0.125 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0728 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 68.25 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.228 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
