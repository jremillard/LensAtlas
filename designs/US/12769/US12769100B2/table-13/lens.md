# Zoom lens, 19 elements, 51.518 to 582.185 mm, f/4.6 to 8.2

- lens: US12769100B2/table-13
- source: US12769100B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.518 to 582.185
- f_number: 4.6 to 8.2
- half_field_deg: 15.4 to 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging device". It has 19 elements
and 2 aspheric surfaces. The focal length is 51.518 to 582.185 mm at f/4.6 to 8.2, with a half field
of 15.4 to 1.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d26 | d28 | d31 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 51.518 | 4.6 | 15.399 | 1 | 35.638 | 19.388 | 23.346 | 6.257 | 3.916 | 13.488 |
| 2 | 173.153 | 6.5 | 4.578 | 55.62 | 23.564 | 2.835 | 14.002 | 15.601 | 6.835 | 28.691 |
| 3 | 582.185 | 8.2 | 1.376 | 82.334 | 1.5 | 6.054 | 0.997 | 28.606 | 1 | 62.564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.851 | 1.2 | 1.8707 / 40.73 | element 1 |
| 2 | 74.926 | 10.737 | 1.437 / 95.1 | element 2 |
| 3 | -976.687 | 0.2 | air |  |
| 4 | 75.504 | 10.535 | 1.497 / 81.61 | element 3 |
| 5 | -1427.877 | d5 | air |  |
| 6 | 60.35 | 3.937 | 1.84666 / 23.78 | element 4 |
| 7 | -75.869 | 0.8 | 1.59282 / 68.62 | element 5 |
| 8 | 48.223 | 5.494 | air |  |
| 9 | -429.392 | 0.8 | 1.8707 / 40.73 | element 6 |
| 10 | 67.831 | 2.545 | air |  |
| 11 | -41.475 | 1 | 1.95375 / 32.32 | element 7 |
| 12 | 213.032 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 49.394 | 2.781 | 1.6968 / 55.46 | element 8 |
| 15 | -196.292 | 0.2 | air |  |
| 16 | 849.274 | 3.536 | 1.72825 / 28.32 | element 9 |
| 17 | -26.315 | 0.8 | 2.001 / 29.13 | element 10 |
| 18 | 501.04 | 0.5 | air |  |
| 19 | 52.271 | 0.8 | 1.8042 / 46.5 | element 11 |
| 20 | 28.82 | 4 | 1.5168 / 64.2 | element 12 |
| 21 | -270.889 | d21 | air |  |
| 22 | 29.854 | 4.209 | 1.61881 / 63.85 | element 13, asphere |
| 23 | -41.616 | 0.7 | air | asphere |
| 24 | -110.467 | 0.8 | 1.83481 / 42.72 | element 14 |
| 25 | 19.923 | 4.284 | 1.51742 / 52.15 | element 15 |
| 26 | -65.228 | d26 | air |  |
| 27 | 70.882 | 0.8 | 1.72916 / 54.67 | element 16 |
| 28 | 28.742 | d28 | air |  |
| 29 | -72.596 | 0.8 | 1.72916 / 54.67 | element 17 |
| 30 | 20.652 | 4.707 | 1.6727 / 32.17 | element 18 |
| 31 | -37.915 | d31 | air |  |
| 32 | -39.396 | 0.8 | 1.755 / 52.32 | element 19 |
| 33 | -5675.591 | d33 | air |  |
| 34 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -2.85421E-06 | 2.61263E-08 | -7.89966E-11 | -2.15051E-12 | 2.4809E-14 |
| 23 | 0 | 8.93951E-06 | 4.07104E-08 | -6.18707E-10 | 3.43819E-12 | 4.07348E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.518 | mm | 0.206 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 173.153 | mm | 0.693 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 582.185 | mm | 2.33 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
