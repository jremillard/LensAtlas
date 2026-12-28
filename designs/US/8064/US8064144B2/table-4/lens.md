# Zoom lens, 12 elements, 4.713 to 97.716 mm, f/2.9 to 5.05

- lens: US8064144B2/table-4
- source: US8064144B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.713 to 97.716
- f_number: 2.9 to 5.05
- half_field_deg: 39.06 to 2.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.713 to 97.716 mm at f/2.9 to 5.05,
with a half field of 39.06 to 2.07 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7135 | 2.90061 | 39.0553 | 0.6545 | 28.3328 | 5.977 | 5.8414 | 0.370016 |
| 2 | 32.2077 | 3.42257 | 6.3899 | 25.5533 | 3.0495 | 6.9976 | 12.05 | 0.370014 |
| 3 | 97.7165 | 5.05142 | 2.0709 | 32.6164 | 1.3091 | 25.9569 | 1.8838 | 0.369139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.52425 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 32.16757 | 6 | 1.497 / 81.6 | element 2 |
| 3 | -474.3644 | 0.15 | air |  |
| 4 | 31.42311 | 3.2 | 1.60311 / 60.7 | element 3 |
| 5 | 71.93247 | d5 | air |  |
| 6 | 85.97154 | 0.7 | 1.90366 / 31.3 | element 4 |
| 7 | 7.7875 | 4.7 | air |  |
| 8 | -20.49027 | 0.8 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 31.55131 | 0.85 | air | asphere |
| 10 | 20.4961 | 2.45 | 1.92286 / 20.9 | element 6 |
| 11 | -33.70458 | 0.6 | 1.83481 / 42.7 | element 7 |
| 12 | 150.0776 | d12 | air |  |
| 13 | infinity | 2.3 | air | stop |
| 14 | 8.35327 | 1.9 | 1.6968 / 55.5 | element 8 |
| 15 | 53.32427 | 2.25 | air |  |
| 16 | 9.98413 | 1.58 | 1.66547 / 55.2 | element 9, asphere |
| 17 | -21.94441 | 0.5 | 1.71736 / 29.5 | element 10 |
| 18 | 6.46504 | d18 | air |  |
| 19 | 13.63884 | 3.8 | 1.60602 / 57.4 | element 11, asphere |
| 20 | -10.92392 | 0.6 | 1.68893 / 31.2 | element 12 |
| 21 | -48.40053 | d21 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -6.51516 | 1.8547E-04 | -2.94467E-06 | 3.17185E-08 | 9.46754E-10 | -4.06466E-11 |
| 9 | 19.6222 | 1.45329E-04 | -5.97511E-06 | 1.32603E-07 | -3.11453E-09 | -4.13309E-12 |
| 16 | 0 | -3.49509E-04 | -1.57238E-06 | -9.09262E-07 | 4.55753E-08 | 0 |
| 19 | 0 | -1.00133E-05 | 1.18861E-06 | -1.20988E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7135 | mm | 0.0189 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.36998 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.0553 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 32.2077 | mm | 0.129 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36997 | mm | 0.0161 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 97.7165 | mm | 0.391 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.3699 | mm | 0.0489 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
