# Zoom lens, 16 elements, 3.71 to 315 mm, f/3.3 to 7.5

- lens: US9453992B2/example-1
- source: US9453992B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 315
- f_number: 3.3 to 7.5
- half_field_deg: 40.59 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.71 to 315 mm at f/3.3 to
7.5, with a half field of 40.59 to 0.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.71 | 3.3 | 40.59 | 0.75 | 32.61 | 12.23 | 2.56 | 5.29 | 9.69 |
| 2 | 35.49 | 4.98 | 6.23 | 44.03 | 6.77 | 1.42 | 8.63 | 10.12 | 25.2 |
| 3 | 315 | 7.5 | 0.7 | 70.55 | 0.42 | 0.72 | 7.66 | 32 | 7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.047 | 1.45 | 1.883 / 40.8 | element 1 |
| 2 | 53.453 | 5.75 | 1.43875 / 94.9 | element 2 |
| 3 | 1706.344 | 0.05 | air |  |
| 4 | 55.398 | 4.25 | 1.43875 / 94.9 | element 3 |
| 5 | 285.779 | 0.05 | air |  |
| 6 | 70.212 | 3.05 | 1.43875 / 94.9 | element 4 |
| 7 | 257.657 | d7 | air |  |
| 8 | 297.982 | 0.75 | 1.883 / 40.8 | element 5 |
| 9 | 8.039 | 3.68 | air |  |
| 10 | 77.382 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 19.994 | 1.79 | air |  |
| 12 | -32.164 | 0.6 | 1.91082 / 35.3 | element 7 |
| 13 | 53.155 | 0.1 | air |  |
| 14 | 20.194 | 1.95 | 1.95906 / 17.5 | element 8 |
| 15 | -168.028 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 11.773 | 2.6 | 1.55332 / 71.7 | element 9, asphere |
| 18 | 229.074 | 2.14 | air | asphere |
| 19 | 14.958 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 10.906 | 0.42 | air |  |
| 21 | 16.74 | 0.6 | 2.0033 / 28.3 | element 11 |
| 22 | 10.647 | 2.55 | 1.497 / 81.5 | element 12 |
| 23 | -16.45 | d23 | air |  |
| 24 | -142.611 | 0.5 | 1.7859 / 44.2 | element 13 |
| 25 | 11 | 1.1 | 1.69895 / 30.1 | element 14 |
| 26 | 28.141 | d26 | air |  |
| 27 | 21.379 | 3.25 | 1.51823 / 58.9 | element 15 |
| 28 | -13.751 | 0.5 | 2.00069 / 25.5 | element 16 |
| 29 | -21.144 | d29 | air |  |
| 30 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -3.07501 | 1.80616E-04 | -1.99657E-06 |
| 18 | 0 | 6.32826E-05 | -1.53078E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.71 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.49 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.23 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 315 | mm | 1.26 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.03 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
