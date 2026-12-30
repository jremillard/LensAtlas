# Zoom lens, 18 elements, 56.6 to 195 mm, f/4.46 to 6.45

- lens: US9664885B2/table-3
- source: US9664885B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 195
- f_number: 4.46 to 6.45
- half_field_deg: 13.57 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including zoom lens". It has 18 elements and 2 aspheric surfaces. The focal length is 56.6 to 195 mm
at f/4.46 to 6.45, with a half field of 13.57 to 4.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.46 | 13.57 | 1.33 | 14.51 | 2 | 1 |
| 2 | 136 | 5.63 | 5.74 | 25.77 | 4.23 | 3.94 | 13.12 |
| 3 | 195 | 6.45 | 4.01 | 32.43 | 0.8 | 2.62 | 24.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.766 | 3 | 1.51633 / 64.1 | element 1 |
| 2 | 212.962 | 0.2 | air |  |
| 3 | 70.883 | 1.5 | 1.80400 / 46.6 | element 2 |
| 4 | 31.184 | 5.2 | 1.49700 / 81.5 | element 3 |
| 5 | -375.597 | d5 | air |  |
| 6 | -138.738 | 0.9 | 1.69680 / 55.5 | element 4 |
| 7 | 16.208 | 2.7 | 1.84666 / 23.8 | element 5 |
| 8 | 36.944 | 2.05 | air |  |
| 9 | -36.879 | 0.9 | 1.83400 / 37.2 | element 6 |
| 10 | 199.896 | d10 | air |  |
| 11 | 24.320 | 3.6 | 1.80610 / 33.3 | element 7 |
| 12 | -227.270 | 1.9 | air |  |
| 13 | 14.148 | 5 | 1.49700 / 81.5 | element 8 |
| 14 | -347.930 | 0.9 | 1.92286 / 18.9 | element 9 |
| 15 | 25.659 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 142.182 | 2.2 | 1.85400 / 40.4 | element 10, asphere |
| 18 | 5000.000 | 3.5 | air | asphere |
| 19 | -102.959 | 1.5 | 1.92286 / 18.9 | element 11 |
| 20 | -29.036 | 0.6 | 1.74950 / 35.3 | element 12 |
| 21 | 23.182 | 3 | air |  |
| 22 | 15.754 | 2.8 | 1.49700 / 81.5 | element 13 |
| 23 | -42.810 | d23 | air |  |
| 24 | 354.884 | 0.6 | 1.80610 / 40.9 | element 14 |
| 25 | 11.854 | 2 | 1.51823 / 58.9 | element 15 |
| 26 | 35.655 | 10.51 | air |  |
| 27 | -31.777 | 3.3 | 2.00100 / 29.1 | element 16 |
| 28 | -14.648 | 1 | 1.60311 / 60.6 | element 17 |
| 29 | -333.333 | d29 | air |  |
| 30 | -199.416 | 2 | 1.84666 / 23.8 | element 18 |
| 31 | -54.977 | 15 | air |  |
| 32 | infinity | 1.5 | 1.54400 / 60.0 | prism, filter or cover glass |
| 33 | infinity | 1.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -4.6382E-05 | 1.13035E-06 | 6.99966E-09 | -3.11259E-11 | -6.86937E-13 |
| 18 | 0 | 4.72363E-05 | 1.54569E-06 | 9.36013E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.73 | mm | 0.0283 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 136 | mm | 0.544 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.73 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.73 | mm | 0.0975 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.01 deg, position 3 | 13.66 | mm | 0.297 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
