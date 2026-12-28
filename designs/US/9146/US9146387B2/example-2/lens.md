# Zoom lens, 12 elements, 3.04 to 135.6 mm, f/1.44 to 5

- lens: US9146387B2/example-2
- source: US9146387B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.04 to 135.6
- f_number: 1.44 to 5
- half_field_deg: 36.5 to 1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 12 elements and 3 aspheric surfaces. The focal length is 3.04 to 135.6 mm at
f/1.44 to 5, with a half field of 36.5 to 1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.04 | 1.44 | 36.5 | 0.62 | 28.24 | 5.32 | 10.07 | 5.39 |
| 2 | 41.82 | 4.57 | 3.1 | 24.37 | 4.5 | 4.75 | 4.61 | 11.42 |
| 3 | 135.6 | 5 | 1 | 27.61 | 1.26 | 1.5 | 18.26 | 1.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.255 | 1.5 | 2.00069 / 25.5 | element 1 |
| 2 | 45.274 | 4.72 | 1.497 / 81.5 | element 2 |
| 3 | -211.332 | 0.15 | air |  |
| 4 | 40.707 | 2.82 | 1.497 / 81.5 | element 3 |
| 5 | 199.92 | 0.15 | air |  |
| 6 | 25.419 | 2.89 | 1.59522 / 67.7 | element 4 |
| 7 | 59.842 | d7 | air |  |
| 8 | 60.407 | 0.6 | 1.91082 / 35.3 | element 5 |
| 9 | 5.254 | 3.05 | air |  |
| 10 | -21.068 | 0.5 | 1.91082 / 35.3 | element 6 |
| 11 | 20.67 | 0.1 | air |  |
| 12 | 11.126 | 1.65 | 1.95906 / 17.5 | element 7 |
| 13 | -65.729 | 0.5 | 1.883 / 40.8 | element 8 |
| 14 | 37.254 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 9.954 | 4.63 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -49.599 | 0.15 | air | asphere |
| 18 | 17.538 | 0.6 | 2.00069 / 25.5 | element 10 |
| 19 | 9.021 | d19 | air |  |
| 20 | 14.395 | 3.39 | 1.59201 / 67 | element 11, asphere |
| 21 | -14.564 | 0.5 | 1.95906 / 17.5 | element 12 |
| 22 | -21.653 | d22 | air |  |
| 23 | infinity | 1.85 | 1.51633 / 64.1 |  |
| 24 | infinity | 3.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.679225 | -7.55038E-08 | 2.57124E-07 | 3.13755E-09 |
| 17 | -19.1606 | 8.21049E-05 | 0 | 0 |
| 20 | 0.025118 | -5.07213E-05 | -5.77834E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.04 | mm | 0.0122 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.52 | mm | 0.0421 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 41.82 | mm | 0.167 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.55 | mm | 0.0662 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 135.6 | mm | 0.542 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.15 | mm | 0.0678 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_3` (calculated 6.08214): the patent means something else, or the number is
  misprinted.
