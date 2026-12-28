# Zoom lens, 12 elements, 5.152 to 24.236 mm, f/4.08 to 6.07

- lens: US7835089B2/example-2
- source: US7835089B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.152 to 24.236
- f_number: 4.08 to 6.07
- half_field_deg: 40.17 to 9.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus having the same, and
manufacturing method". It has 12 elements and 5 aspheric surfaces. The focal length is 5.152 to
24.236 mm at f/4.08 to 6.07, with a half field of 40.17 to 9.39 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15199 | 4.08367 | 40.16795 | 0.5 | 8.95018 | 8.666 | 1 | 6.17383 | 0.599598 |
| 2 | 10.14958 | 4.47159 | 21.66401 | 5.2048 | 4.24539 | 5.68519 | 2.1819 | 7.97272 | 0.598863 |
| 3 | 24.23632 | 6.0696 | 9.39123 | 8.85022 | 0.6 | 1 | 2.42232 | 12.41749 | 0.596872 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.0669 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 9.0068 | 2.68 | air |  |
| 3 | infinity | 8.4 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.4622 | 2.55 | 1.6935 / 53.22 | element 2, asphere |
| 6 | -17.3557 | d6 | air | asphere |
| 7 | -34.4164 | 0.7 | 1.76546 / 46.73 | element 3 |
| 8 | 6.3406 | 1 | air | asphere |
| 9 | -20.2197 | 0.5 | 1.882997 / 40.76 | element 4 |
| 10 | 7.3962 | 1.8 | 1.92286 / 20.88 | element 5 |
| 11 | -76.131 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 8.9612 | 1.3 | 1.6935 / 53.22 | element 6 |
| 14 | -31.5432 | 0.1 | air | asphere |
| 15 | 6.9664 | 1.55 | 1.518229 / 58.93 | element 7 |
| 16 | -12.2345 | 0.4 | 1.882997 / 40.76 | element 8 |
| 17 | 7.8809 | d17 | air |  |
| 18 | 14.0041 | 3.45 | 1.6935 / 53.22 | element 9, asphere |
| 19 | -5.5107 | 0.65 | 1.903658 / 31.31 | element 10 |
| 20 | -10.7103 | d20 | air |  |
| 21 | 16.3845 | 2.6 | 1.603001 / 65.44 | element 11 |
| 22 | -7.2652 | 0.5 | 1.834 / 37.16 | element 12 |
| 23 | 14.16 | d23 | air |  |
| 24 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.7564E-05 | -9.2205E-08 | -6.8236E-09 |
| 6 | 0 | 2.2928E-05 | 1.1536E-07 | -5.2881E-09 |
| 8 | 0 | -4.4369E-04 | -3.3119E-06 | -3.3901E-08 |
| 14 | 0 | 3.6738E-05 | -5.0097E-07 | 0 |
| 18 | 2.7416 | -2.7725E-04 | 2.0426E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15199 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59964 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.16795 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.14958 | mm | 0.0406 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5989 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 24.23632 | mm | 0.0969 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59699 | mm | 0.0121 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
