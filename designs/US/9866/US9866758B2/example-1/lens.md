# Zoom lens, 14 elements, 3.71 to 210 mm, f/3.5 to 7.07

- lens: US9866758B2/example-1
- source: US9866758B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 210
- f_number: 3.5 to 7.07
- half_field_deg: 40.59 to 1.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 3.71 to 210 mm
at f/3.5 to 7.07, with a half field of 40.59 to 1.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.71 | 3.5 | 40.59 | 0.75 | 29.71 | 16.6 | 2.85 | 2.98 | 8.69 |
| 2 | 10.68 | 4.5 | 19.95 | 5.98 | 6.82 | 10.12 | 3.9 | 10.88 | 15.58 |
| 3 | 210 | 7.07 | 1.06 | 69.14 | 1.19 | 0.36 | 10.94 | 24.29 | 8.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.088 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 54.874 | 5.15 | 1.497 / 81.5 | element 2 |
| 3 | -211.867 | 0.05 | air |  |
| 4 | 46.621 | 3.5 | 1.497 / 81.5 | element 3 |
| 5 | 149.51 | d5 | air |  |
| 6 | 582.612 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 8.659 | 3.6 | air |  |
| 8 | 89.598 | 0.6 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 22.291 | 2.07 | air | asphere |
| 10 | -48.321 | 0.6 | 2.001 / 29.1 | element 6 |
| 11 | 48.321 | 0.1 | air |  |
| 12 | 22.071 | 2.3 | 1.95906 / 17.5 | element 7 |
| 13 | -83.22 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.687 | 2.65 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -51.163 | 1.88 | air | asphere |
| 17 | 26.149 | 0.6 | 1.804 / 46.6 | element 9 |
| 18 | 10.189 | 0.41 | air |  |
| 19 | 14.465 | 0.6 | 2.001 / 29.1 | element 10 |
| 20 | 9.521 | 2.65 | 1.497 / 81.5 | element 11 |
| 21 | -32.633 | d21 | air |  |
| 22 | 45.644 | 0.7 | 1.48749 / 70.2 | element 12 |
| 23 | 16.453 | d23 | air |  |
| 24 | 22.569 | 2.1 | 1.883 / 40.8 | element 13 |
| 25 | -26.062 | 0.5 | 2.00069 / 25.5 | element 14 |
| 26 | 280.702 | d26 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 7.20275E-05 | -8.26748E-08 | 5.62097E-09 |
| 9 | 0 | 4.04869E-05 | 4.3625E-07 | -3.95438E-09 |
| 15 | -0.927507 | -2.01895E-05 | 1.46446E-06 | -2.74389E-08 |
| 16 | 0 | -8.95624E-07 | 1.40143E-06 | -3.17865E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.22 | mm | 0.0409 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.68 | mm | 0.0427 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.1 | mm | 0.0684 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.73 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
