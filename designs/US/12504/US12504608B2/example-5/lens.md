# Zoom lens, 8 elements, 16.23 to 43.1 mm, f/3.61 to 6.44

- lens: US12504608B2/example-5
- source: US12504608B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.23 to 43.1
- f_number: 3.61 to 6.44
- half_field_deg: 32.27 to 17.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
same, and imaging system". It has 8 elements and 3 aspheric surfaces. The focal length is 16.23 to
43.1 mm at f/3.61 to 6.44, with a half field of 32.27 to 17.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 16.23 | 3.61 | 32.27 | 28.75 | 5.45 | 6.44 | 6.58 |
| 2 | 34.9 | 5.1 | 20.4 | 6.96 | 6.5 | 6.85 | 23.57 |
| 3 | 43.1 | 6.44 | 17.59 | 3.2 | 6.5 | 7.57 | 30.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.809 | 1.5 | 1.72916 / 54.7 | element 1 |
| 2 | 17.097 | 5.16 | air |  |
| 3 | 20.021 | 3.05 | 1.86966 / 20 | element 2 |
| 4 | 27.367 | d4 | air |  |
| 5 | 55.63 | 2.98 | 1.56883 / 56.4 | element 3 |
| 6 | -51.682 | 2.2 | air |  |
| 7 | 19.665 | 4.35 | 1.744 / 44.8 | element 4 |
| 8 | -25.43 | 0.8 | 1.85478 / 24.8 | element 5 |
| 9 | 43.298 | 2.67 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -11.905 | 2.8 | 1.52996 / 55.8 | element 6 |
| 12 | -9.55 | d12 | air | asphere |
| 13 | -44.138 | 1.8 | 1.52996 / 55.8 | element 7, asphere |
| 14 | -267.817 | d14 | air | asphere |
| 15 | -53.904 | 2.68 | 1.76385 / 48.5 | element 8 |
| 16 | -40.703 | 9.31 | air |  |
| 17 | infinity | 1.24 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 1.41225E-04 | 3.07007E-08 | 9.90101E-09 | 0 |
| 13 | 0 | -1.61841E-04 | -2.52945E-06 | 0 | 0 |
| 14 | 0 | -2.11078E-04 | -1.23425E-06 | 1.6606E-10 | 4.99808E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.23 | mm | 0.0649 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.87 | mm | 0.0435 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 34.9 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.87 | mm | 0.0435 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 43.1 | mm | 0.172 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.87 | mm | 0.0435 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
