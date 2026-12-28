# Zoom lens, 10 elements, 4.92 to 22.64 mm, f/2.21 to 5.5

- lens: US12265206B2/example-2
- source: US12265206B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.92 to 22.64
- f_number: 2.21 to 5.5
- half_field_deg: 40.3 to 8.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
10 elements and 2 aspheric surfaces. The focal length is 4.92 to 22.64 mm at f/2.21 to 5.5, with a
half field of 40.3 to 8.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 4.92 | 2.21 | 40.3 | 15.24 | 0.48 |
| 2 | 13.78 | 3.85 | 13.2 | 3.01 | 7.88 |
| 3 | 22.64 | 5.5 | 8.05 | 0.35 | 15.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.768 | 1.63 | 2.001 / 29.1 | element 1 |
| 2 | -17.897 | 0.6 | 1.90525 / 35 | element 2 |
| 3 | 9.046 | 2.08 | air |  |
| 4 | -150.026 | 0.45 | 1.497 / 81.5 | element 3 |
| 5 | 9.573 | 2.09 | 2.0509 / 26.9 | element 4 |
| 6 | 42.132 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 10.408 | 1.7 | 1.6935 / 53.2 | element 5, asphere |
| 9 | 16.897 | 0.15 | air | asphere |
| 10 | 7.844 | 3.78 | 1.497 / 81.5 | element 6 |
| 11 | -6.11 | 0.28 | air |  |
| 12 | -9.386 | 0.45 | 1.95906 / 17.5 | element 7 |
| 13 | -14.553 | 1.69 | air |  |
| 14 | 74.3 | 3.18 | 1.85025 / 30.1 | element 8 |
| 15 | -19.106 | 0.72 | air |  |
| 16 | -4.859 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | -29.6 | d17 | air |  |
| 18 | 34.035 | 1.11 | 1.92286 / 18.9 | element 10 |
| 19 | -70.152 | 0.9 | air |  |
| 20 | infinity | 0.5 | 1.52 / 61.4 |  |
| 21 | infinity | 2.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.91818E-04 | -1.64329E-05 | -2.25232E-06 | 1.37587E-08 |
| 9 | 0 | 7.93148E-05 | 1.7723E-05 | -4.22171E-06 | 2.57401E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.92 | mm | 0.0197 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.13 | mm | 0.00852 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.3 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.78 | mm | 0.0551 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.13 | mm | 0.00852 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 22.64 | mm | 0.0906 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.13 | mm | 0.0113 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 2.15573), `bf_2` (calculated 2.18965), `bf_3` (calculated
  2.24086): printed BF 2.13 is the last space; the paraxial focus of the printed (rounded) data lies
  0.03-0.11 mm further, while all unit and cemented-lens focal lengths reproduce.
