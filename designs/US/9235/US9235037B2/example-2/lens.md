# Zoom lens, 9 elements, 12.238 to 39.198 mm, f/3.62 to 5.74

- lens: US9235037B2/example-2
- source: US9235037B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.238 to 39.198
- f_number: 3.62 to 5.74
- half_field_deg: 45.7 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 9 aspheric surfaces. The focal length is 12.238 to 39.198 mm at f/3.62
to 5.74, with a half field of 45.7 to 15.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 12.238 | 3.623 | 45.7 | 21.371 | 2.963 | 6.523 |
| 2 | 21.897 | 4.468 | 26.6 | 8.88 | 7.372 | 10.138 |
| 3 | 39.198 | 5.736 | 15.4 | 1.55 | 14.846 | 14.711 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.137 | 0.8 | 1.883 / 40.76 | element 1 |
| 2 | 10.297 | 4.648 | air |  |
| 3 | -598.623 | 0.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | 18.149 | 0.2 | air | asphere |
| 5 | 20.632 | 2.125 | 1.84666 / 23.78 | element 3 |
| 6 | 77.931 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 12.153 | 2.368 | 1.6935 / 53.18 | element 4, asphere |
| 9 | -53.853 | 1.749 | air | asphere |
| 10 | 16.081 | 0.7 | 2.001 / 29.13 | element 5 |
| 11 | 11.478 | 1.177 | air |  |
| 12 | 23.763 | 0.4 | 1.90366 / 31.32 | element 6 |
| 13 | 9.5 | 3.221 | 1.497 / 81.54 | element 7 |
| 14 | -17.393 | d14 | air | asphere |
| 15 | -24.713 | 0.6 | 1.53071 / 55.69 | element 8, asphere |
| 16 | 21.274 | d16 | air | asphere |
| 17 | -251.001 | 3.3 | 1.76802 / 49.24 | element 9, asphere |
| 18 | -24.035 | 13.974 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.8576E-04 | 1.7552E-05 | -3.6978E-07 | 4.0188E-09 | -1.791E-11 |
| 4 | 0 | -5.5517E-04 | 1.8119E-05 | -3.9773E-07 | 4.4257E-09 | -2.0135E-11 |
| 8 | 0 | -5.5324E-05 | -1.0806E-06 | 6.2866E-08 | -1.3181E-09 | 0 |
| 9 | 0 | 8.0278E-05 | -9.0607E-07 | 5.3088E-08 | -1.2194E-09 | 0 |
| 14 | 0 | -4.5593E-05 | 7.2127E-07 | -3.1059E-08 | 7.7622E-10 | 0 |
| 15 | 0 | 1.3073E-03 | -5.9677E-05 | 1.742E-06 | -2.2403E-08 | 0 |
| 16 | 0 | 1.3701E-03 | -5.5301E-05 | 1.5193E-06 | -1.8679E-08 | 0 |
| 17 | 0 | 2.3484E-05 | -3.0325E-08 | 4.1172E-09 | -3.9432E-11 | 1.272E-13 |
| 18 | 0 | 2.7567E-05 | -9.5799E-08 | 3.163E-09 | -2.4649E-11 | 7.79E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.238 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.974 | mm | 0.0559 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.7 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.897 | mm | 0.0876 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.974 | mm | 0.0559 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.6 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 39.198 | mm | 0.157 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.974 | mm | 0.0559 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.4 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
