# Zoom lens, 7 elements, 5.08 to 20.32 mm, f/2.62 to 6.11

- lens: US8081253B2/example-8
- source: US8081253B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 20.32
- f_number: 2.62 to 6.11
- half_field_deg: 39.17 to 10.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 7 aspheric surfaces. The focal length is 5.08 to 20.32 mm at
f/2.62 to 6.11, with a half field of 39.17 to 10.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 2.62 | 39.175 | 13.39 | 1.5 | 2 | 3.44 |
| 2 | 8.03 | 3.32 | 25.5 | 7.44 | 3.3 | 4.08 | 2.84 |
| 3 | 20.32 | 6.11 | 10.545 | 0.8 | 5 | 15.54 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -170.588 | 0.8 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 5.417 | 2.5 | air | asphere |
| 3 | 11.124 | 1.17 | 1.94595 / 17.98 | element 2 |
| 4 | 26.213 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 4.583 | 1.86 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -23.511 | 0.1 | air | asphere |
| 8 | 7.514 | 1.42 | 2.10225 / 16.8 | element 4 |
| 9 | 4.164 | d9 | air | asphere |
| 10 | 36.252 | 1 | 1.68893 / 31.07 | element 5 |
| 11 | 33.205 | d11 | air | asphere |
| 12 | -20 | 0.8 | 1.52542 / 55.78 | element 6 |
| 13 | -23.25 | 0.1 | air |  |
| 14 | -100 | 1.68 | 1.52542 / 55.78 | element 7 |
| 15 | -9.013 | d15 | air | asphere |
| 16 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.6394E-04 | -1.77404E-06 | 1.1085E-08 |
| 2 | -1.104 | 4.7131E-04 | 4.05687E-06 | 0 |
| 6 | -1.64 | 1.5766E-03 | -8.51162E-06 | 0 |
| 7 | 0 | 2.75909E-04 | -1.55051E-05 | 1.07061E-06 |
| 9 | 0.401 | 4.74056E-04 | 7.93782E-05 | 0 |
| 11 | 0 | 3.16241E-04 | 2.13256E-05 | 0 |
| 15 | -1.481 | 3.76868E-04 | -1.35515E-05 | 1.26799E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.91 | mm | 0.0196 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.175 deg, position 1 | 3.82 | mm | 0.0764 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 8.03 | mm | 0.0321 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.31 | mm | 0.0172 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 20.32 | mm | 0.0813 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.47 | mm | 0.0139 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 4.32782): printed BF 4.31 is the air-converted sum of the
  spaces; paraxial focus is 4.33.
- **Doubtful value** `bf_3` (calculated 3.5232): printed BF 3.47 is the sum of the spaces; paraxial
  focus of the printed table is 3.52.
