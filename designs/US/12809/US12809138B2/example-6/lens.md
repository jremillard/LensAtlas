# Zoom lens, 10 elements, 14.47 to 28.47 mm, f/4.1 to 6.22

- lens: US12809138B2/example-6
- source: US12809138B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.47 to 28.47
- f_number: 4.1 to 6.22
- half_field_deg: 43.35 to 25.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus having
the same". It has 10 elements and 4 aspheric surfaces. The focal length is 14.47 to 28.47 mm at
f/4.1 to 6.22, with a half field of 43.35 to 25.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 14.47 | 4.1 | 43.35 | 15.12 | 1.64 | 1.83 |
| 2 | 19.96 | 5.01 | 34.39 | 7.96 | 0.67 | 9.96 |
| 3 | 28.47 | 6.22 | 25.63 | 0.79 | 4.33 | 13.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.086 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 11.534 | 5.04 | air |  |
| 3 | 35.096 | 2.5 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 18.745 | 1.76 | air | asphere |
| 5 | 34.034 | 2.4 | 1.84666 / 23.8 | element 3 |
| 6 | 247.52 | d6 | air |  |
| 7 | 21.135 | 3.07 | 1.7725 / 49.6 | element 4 |
| 8 | -83.384 | 2.42 | air |  |
| 9 | infinity | 1.42 | air | stop |
| 10 | 11.906 | 1.79 | 1.60311 / 60.6 | element 5 |
| 11 | 24.109 | 0.36 | air |  |
| 12 | -32.365 | 1.05 | 1.72151 / 29.2 | element 6 |
| 13 | 11.247 | 0.46 | air |  |
| 14 | 18.005 | 2.74 | 1.60311 / 60.6 | element 7 |
| 15 | -16.851 | d15 | air |  |
| 16 | -20.785 | 2 | 1.5311 / 55.9 | element 8, asphere |
| 17 | -46.785 | d17 | air | asphere |
| 18 | 227.811 | 1 | 1.65844 / 50.9 | element 9 |
| 19 | 39.504 | 5.98 | air |  |
| 20 | 41.856 | 6.15 | 1.72916 / 54.7 | element 10 |
| 21 | -63.192 | 13.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.05255E-04 | 6.96967E-07 | -3.2046E-09 |
| 4 | 0 | -1.71621E-04 | 6.71606E-07 | -5.21171E-09 |
| 16 | 0 | 2.57526E-04 | 2.11426E-06 | -6.79744E-08 |
| 17 | 0 | 2.59203E-04 | 1.45831E-06 | -4.89468E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.47 | mm | 0.0579 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.08 | mm | 0.0523 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.35 deg, position 1 | 11.42 | mm | 0.228 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 19.96 | mm | 0.0798 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.08 | mm | 0.0523 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 28.47 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.08 | mm | 0.0523 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
