# Zoom lens, 18 elements, 71.76 to 196.292 mm, f/4.12

- lens: US9880374B2/embodiment-3
- source: US9880374B2
- example: Embodiment 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.76 to 196.292
- f_number: 4.12
- half_field_deg: 15.98 to 5.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 18
elements and 2 aspheric surfaces. The focal length is 71.76 to 196.292 mm at f/4.12, with a half
field of 15.98 to 5.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d7 | d14 | d24 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.76 | 4.12 | 15.982 | 2 | 5.14 | 24.808 | 2.613 | 41.158 |
| 2 | 119.981 | 4.12 | 9.449 | 22.876 | 16.148 | 13.8 | 5.356 | 38.414 |
| 3 | 196.292 | 4.12 | 5.772 | 31.45 | 28.154 | 1.794 | 6.125 | 37.646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.386 | 2 | 1.9537 / 32.32 | element 1 |
| 2 | 79.149 | 7.818 | 1.497 / 81.61 | element 2 |
| 3 | 601.791 | 0.2 | air |  |
| 4 | 86.028 | 7.78 | 1.437 / 95.1 | element 3 |
| 5 | -2138.421 | d5 | air |  |
| 6 | 76.177 | 3 | 1.6727 / 32.17 | element 4 |
| 7 | 92.988 | d7 | air |  |
| 8 | 45.912 | 1.2 | 1.9108 / 35.25 | element 5 |
| 9 | 24.718 | 7.954 | air |  |
| 10 | -164.311 | 1.2 | 1.497 / 81.61 | element 6 |
| 11 | 26.383 | 3.464 | 1.9212 / 23.96 | element 7 |
| 12 | 80.965 | 3.234 | air |  |
| 13 | -43.872 | 1.2 | 1.883 / 40.81 | element 8 |
| 14 | -216.986 | d14 | air |  |
| 15 | 38.298 | 3.829 | 2.001 / 29.13 | element 9 |
| 16 | -2392.431 | 2.846 | air |  |
| 17 | infinity | 2.309 | air | stop |
| 18 | 28.81 | 5.826 | 1.5928 / 68.62 | element 10 |
| 19 | -50.541 | 1.5 | 2.0006 / 25.46 | element 11 |
| 20 | 26.515 | 3.289 | air |  |
| 21 | 30.151 | 4.824 | 1.4971 / 81.56 | element 12, asphere |
| 22 | -42.585 | 0.2 | air | asphere |
| 23 | 109.437 | 1.5 | 1.9229 / 20.88 | element 13 |
| 24 | 256.491 | d24 | air |  |
| 25 | -125.044 | 3.812 | 1.8467 / 23.78 | element 14 |
| 26 | -23.647 | 1 | 2.001 / 29.13 | element 15 |
| 27 | 37.585 | 6.121 | air |  |
| 28 | 35.133 | 9.058 | 1.623 / 58.12 | element 16 |
| 29 | -33.587 | 3.958 | air |  |
| 30 | 74.529 | 3.773 | 1.8467 / 23.78 | element 17 |
| 31 | -53.237 | 1.388 | air |  |
| 32 | -29.275 | 1.5 | 1.7725 / 49.62 | element 18 |
| 33 | 29.381 | d33 | air |  |
| 34 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -8.9608E-06 | 4.3602E-10 | -1.3596E-10 | 6.2852E-13 |
| 22 | 0 | 4.3555E-06 | -1.2195E-09 | -1.8571E-10 | 8.6257E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.76 | mm | 0.287 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 43.804 | mm | 0.175 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.982 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 119.981 | mm | 0.48 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 41.06 | mm | 0.164 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.449 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 196.292 | mm | 0.785 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.292 | mm | 0.161 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.772 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
