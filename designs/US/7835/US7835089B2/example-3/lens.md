# Zoom lens, 12 elements, 5.152 to 24.236 mm, f/4.12 to 6.04

- lens: US7835089B2/example-3
- source: US7835089B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.152 to 24.236
- f_number: 4.12 to 6.04
- half_field_deg: 40.18 to 9.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus having the same, and
manufacturing method". It has 12 elements and 5 aspheric surfaces. The focal length is 5.152 to
24.236 mm at f/4.12 to 6.04, with a half field of 40.18 to 9.39 degrees. The table gives 3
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
| 1 | 5.15199 | 4.11749 | 40.18289 | 0.5 | 9.08002 | 8.82371 | 1 | 6.11626 | 0.599662 |
| 2 | 10.14959 | 4.50702 | 21.65903 | 5.23786 | 4.34217 | 5.68099 | 2.18397 | 8.07499 | 0.599213 |
| 3 | 24.2364 | 6.03932 | 9.39449 | 8.98004 | 0.59999 | 1 | 2.55813 | 12.38184 | 0.597914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.2773 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 8.9548 | 2.68 | air |  |
| 3 | infinity | 8.4 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.6668 | 2.55 | 1.6935 / 53.22 | element 2, asphere |
| 6 | -17.227 | d6 | air | asphere |
| 7 | -32.5 | 0.7 | 1.755121 / 45.6 | element 3 |
| 8 | 6.2845 | 0.97 | air | asphere |
| 9 | -17.7842 | 0.4 | 1.882997 / 40.76 | element 4 |
| 10 | 7.5992 | 1.8 | 1.92286 / 20.88 | element 5 |
| 11 | -52.9614 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 8.7381 | 1.3 | 1.6935 / 53.22 | element 6 |
| 14 | -29.8645 | 0.1 | air | asphere |
| 15 | 7.2172 | 1.55 | 1.518229 / 58.93 | element 7 |
| 16 | -12.4753 | 0.4 | 1.882997 / 40.76 | element 8 |
| 17 | 7.9213 | d17 | air |  |
| 18 | 14.2955 | 3.45 | 1.6935 / 53.22 | element 9, asphere |
| 19 | -5.5249 | 0.65 | 1.903658 / 31.31 | element 10 |
| 20 | -10.9042 | d20 | air |  |
| 21 | 17.7272 | 2.6 | 1.603001 / 65.44 | element 11 |
| 22 | -7.1407 | 0.4 | 1.834 / 37.16 | element 12 |
| 23 | 16.1148 | d23 | air |  |
| 24 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.8478E-05 | -3.9707E-07 | 2.6125E-09 |
| 6 | 0 | 2.8424E-05 | -1.6747E-07 | 2.8003E-09 |
| 8 | 0 | -4.7218E-04 | -1.4168E-06 | -1.8345E-07 |
| 14 | 0 | 7.1602E-05 | -2.5089E-07 | 0 |
| 18 | 3.2637 | -2.7225E-04 | 1.5896E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15199 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59964 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.18289 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.14959 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59892 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 24.2364 | mm | 0.0969 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59703 | mm | 0.0121 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
