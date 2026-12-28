# Zoom lens, 12 elements, 5.06 to 17.42 mm, f/3.53 to 5.05

- lens: US8270090B2/example-5
- source: US8270090B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 17.42
- f_number: 3.53 to 5.05
- half_field_deg: 40.39 to 12.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 6 aspheric surfaces. The focal length is 5.06 to 17.42 mm at
f/3.53 to 5.05, with a half field of 40.39 to 12.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.53 | 40.39 | 0.6 | 9.64 | 6.52 | 1.51 |
| 2 | 9.4 | 4.36 | 22.185 | 6.19 | 4.05 | 4.49 | 3.54 |
| 3 | 17.42 | 5.05 | 12.105 | 9.73 | 0.5 | 2.05 | 5.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.576 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.865 | 2.12 | air |  |
| 3 | infinity | 8.1 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 14.509 | 0.5 | 1.68893 / 31.16 | element 2, asphere |
| 6 | 16.229 | 2.7 | 1.76802 / 49.24 | element 3, asphere |
| 7 | -22.201 | d7 | air | asphere |
| 8 | 57 | 0.5 | 1.883 / 40.76 | element 4 |
| 9 | 6.9 | 1.04 | air |  |
| 10 | -13.215 | 0.45 | 1.883 / 40.76 | element 5 |
| 11 | 8.234 | 1.13 | 1.92286 / 20.88 | element 6 |
| 12 | -9043.884 | d12 | air |  |
| 13 | 9.884 | 1.51 | 1.62299 / 58.12 | element 7, asphere |
| 14 | -31.235 | 1 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 9.047 | 2.39 | 1.62299 / 58.12 | element 8, asphere |
| 17 | -7.416 | 0.54 | 1.92286 / 20.88 | element 9 |
| 18 | -11.778 | d18 | air |  |
| 19 | -67.084 | 0.5 | 2.0033 / 28.27 | element 10 |
| 20 | 4.329 | 2.38 | 1.51633 / 64.14 | element 11 |
| 21 | 12.252 | 0.99 | air |  |
| 22 | 13.483 | 1.79 | 1.84666 / 23.78 | element 12 |
| 23 | -405.338 | 4.51 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.12745E-04 | 1.63754E-06 | -7.60798E-08 | 2.26275E-09 |
| 6 | 0 | 2.64442E-04 | -4.25493E-06 | 0 | 0 |
| 7 | 0 | -1.66605E-05 | 7.56969E-07 | -4.90942E-08 | 1.9041E-09 |
| 13 | 0 | -1.63972E-04 | -8.11604E-05 | 1.51106E-05 | -8.36047E-07 |
| 14 | 0 | 9.51043E-05 | -9.47965E-05 | 1.78131E-05 | -1.00149E-06 |
| 16 | 0 | -3.56969E-04 | -1.93641E-05 | 2.58109E-06 | -1.18322E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.04 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.39 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.04 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.42 | mm | 0.0697 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.04 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
