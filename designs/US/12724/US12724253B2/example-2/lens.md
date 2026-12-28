# Zoom lens, 9 elements, 3.48 to 17.13 mm, f/1.44 to 2.58

- lens: US12724253B2/example-2
- source: US12724253B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.48 to 17.13
- f_number: 1.44 to 2.58
- half_field_deg: 57.33 to 10.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 9 elements and 4 aspheric surfaces. The focal length is 3.48 to 17.13 mm at
f/1.44 to 2.58, with a half field of 57.33 to 10.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 3.48 | 1.44 | 57.33 | 32.71 | 1.78 | 1.07 |
| 2 | 9.74 | 2.23 | 19 | 7.52 | 2.53 | 9.45 |
| 3 | 17.13 | 2.58 | 10.73 | 0.78 | 10.59 | 10.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.058 | 0.98 | 1.6968 / 55.5 | element 1 |
| 2 | 9.735 | 7.38 | air |  |
| 3 | -24.519 | 0.68 | 1.76802 / 49.2 | element 2, asphere |
| 4 | 27.444 | 2.1 | 1.95906 / 17.5 | element 3 |
| 5 | 1715.781 | d5 | air |  |
| 6 | infinity | 0.08 | air | stop |
| 7 | 11.055 | 3.68 | 1.59201 / 67 | element 4, asphere |
| 8 | -39.998 | 0.87 | air | asphere |
| 9 | 23.181 | 3.61 | 2.001 / 29.1 | element 5 |
| 10 | -14.983 | 0.6 | 1.85478 / 24.8 | element 6 |
| 11 | 8.242 | 2.91 | air |  |
| 12 | 13.11 | 3.96 | 1.497 / 81.5 | element 7 |
| 13 | -15.918 | d13 | air |  |
| 14 | -20.364 | 0.91 | 1.4971 / 81.6 | element 8 |
| 15 | -36.032 | d15 | air | asphere |
| 16 | 10.707 | 1.59 | 1.6968 / 55.5 | element 9 |
| 17 | 11.851 | 2.61 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 1.28585 | 2.45808E-05 |
| 7 | -1.93828 | 7.55192E-05 |
| 8 | -0.90892 | 9.41364E-05 |
| 15 | -1.09444 | 4.35236E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.48 | mm | 0.0139 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.33 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.74 | mm | 0.039 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.14 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.13 | mm | 0.0685 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.14 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
