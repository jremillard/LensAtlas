# Zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.24 to 6

- lens: US7859765B2/example-4
- source: US7859765B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.24 to 6
- half_field_deg: 33.41 to 11.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.24 to 6, with a half field of 33.41 to 11.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.24 | 33.415 | 0.6 | 12.51 | 6.18 | 2.9 |
| 2 | 10.9 | 4.32 | 18.89 | 3.43 | 5.51 | 4.92 | 8.33 |
| 3 | 18.61 | 6 | 11.065 | 0.6 | 1.5 | 4.41 | 15.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.115 | 7.4 | 1.90366 / 31.32 | element 1, asphere |
| 2 | infinity | 0.4 | air |  |
| 3 | 128.034 | 1.5 | 1.7552 / 27.51 | element 2, asphere |
| 4 | -17.211 | d4 | air | asphere |
| 5 | -10.244 | 0.8 | 1.883 / 40.76 | element 3 |
| 6 | 18.146 | 1.54 | 1.82114 / 24.06 | element 4 |
| 7 | -26.128 | d7 | air | asphere |
| 8 | infinity | -0.5 | air | stop |
| 9 | 5.441 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 35.722 | 0.58 | 1.84666 / 23.78 | element 6 |
| 11 | 8.821 | 2.5 | 1.59201 / 67.02 | element 7 |
| 12 | -84.061 | d12 | air | asphere |
| 13 | 74.33 | 1.6 | 1.497 / 81.54 | element 8 |
| 14 | -9.8 | 0.7 | air |  |
| 15 | -6.8 | 0.6 | 1.53996 / 59.46 | element 9, asphere |
| 16 | 1315.793 | d16 | air |  |
| 17 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 18 | infinity | 0.27 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.463 | 1.14372E-04 | 1.27139E-06 | 7.72338E-09 | -5.79803E-10 |
| 3 | 0 | -1.56736E-03 | -3.43864E-05 | -1.1628E-06 | 0 |
| 4 | 0 | -1.05374E-03 | -3.06515E-05 | -2.23376E-07 | 3.46638E-09 |
| 7 | 0 | -5.65781E-05 | 5.12392E-07 | -1.28807E-07 | 9.30988E-09 |
| 9 | 0 | -1.19217E-04 | 9.45301E-07 | 3.71159E-07 | 0 |
| 12 | 0 | 1.46563E-03 | 2.40652E-05 | 5.48591E-06 | 0 |
| 15 | -7.143 | -2.70642E-03 | 1.40791E-04 | -7.41075E-06 | 1.86143E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.415 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.85 | mm | 0.0394 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 17.19 | mm | 0.0688 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
