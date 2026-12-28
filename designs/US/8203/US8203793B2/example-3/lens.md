# Zoom lens, 13 elements, 18.39 to 28.74 mm, f/1.85 to 2.6

- lens: US8203793B2/example-3
- source: US8203793B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.39 to 28.74
- f_number: 1.85 to 2.6
- half_field_deg: 33.56 to 23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 18.39 to 28.74
mm at f/1.85 to 2.6, with a half field of 33.56 to 23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.39 | 1.85 | 33.56 | 31.19 | 34.95 | 0.7 | 9.51 | 0.65 |
| 2 | 22.02 | 2.14 | 28.99 | 22.28 | 31.31 | 6.79 | 10.36 | 6.26 |
| 3 | 28.74 | 2.6 | 23 | 12.34 | 23.24 | 18.32 | 8.29 | 14.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.475 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 25.911 | 5.55 | air |  |
| 3 | 56.069 | 1.75 | 1.6968 / 55.5 | element 2 |
| 4 | 29.986 | 5.91 | air |  |
| 5 | 290.699 | 1.8 | 1.65844 / 50.9 | element 3 |
| 6 | 52.903 | 3.36 | air |  |
| 7 | 1470.281 | 3.6 | 1.52996 / 55.8 | element 4, asphere |
| 8 | 429.394 | d8 | air | asphere |
| 9 | 296.06 | 5.9 | 1.54814 / 45.8 | element 5 |
| 10 | -45.445 | 0.15 | air |  |
| 11 | 67.812 | 3.55 | 1.6727 / 32.1 | element 6 |
| 12 | -527.088 | 1.95 | air |  |
| 13 | -67.641 | 2.2 | 1.65844 / 50.9 | element 7 |
| 14 | -646.266 | d14 | air |  |
| 15 | 85.211 | 2.61 | 1.56384 / 60.7 | element 8, stop |
| 16 | -68.338 | d16 | air |  |
| 17 | 30.967 | 1 | 1.72342 / 38 | element 9 |
| 18 | 20.99 | d18 | air |  |
| 19 | -19.301 | 1.35 | 1.85945 / 25 | element 10 |
| 20 | 93.629 | 7.8 | 1.497 / 81.5 | element 11 |
| 21 | -23.365 | 0.15 | air |  |
| 22 | 142.941 | 8.62 | 1.48749 / 70.2 | element 12 |
| 23 | -29.507 | d23 | air |  |
| 24 | 94.707 | 3.97 | 1.77071 / 23 | element 13 |
| 25 | -176.035 | 10.51 | air |  |
| 26 | infinity | 30.3 | 1.51633 / 64.1 |  |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 21 | 1.6968 / 55.5 |  |
| 29 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 4924.37 | 1.9139E-05 | -4.28805E-08 | 7.78323E-11 | -1.27206E-13 | 0 |
| 8 | 0 | 1.26356E-05 | -3.92255E-08 | 4.55361E-11 | -4.85175E-14 | -6.60374E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.39 | mm | 0.0736 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.25 | mm | 0.0092 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.56 deg, position 1 | 12.2 | mm | 0.244 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 22.02 | mm | 0.0881 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.25 | mm | 0.011 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.99 deg, position 2 | 12.2 | mm | 0.244 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 28.74 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.25 | mm | 0.0144 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.0 deg, position 3 | 12.2 | mm | 0.244 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `bf_1` (calculated 0.269448): printed BF 0.25 for all positions; the table's
  paraxial focus is 0.269.
- **Doubtful value** `bf_2` (calculated 0.262629): printed BF 0.25; the table gives 0.263.
