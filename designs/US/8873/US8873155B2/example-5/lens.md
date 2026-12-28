# Zoom lens, 12 elements, 4.21 to 61.62 mm, f/1.7 to 2.8

- lens: US8873155B2/example-5
- source: US8873155B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.21 to 61.62
- f_number: 1.7 to 2.8
- half_field_deg: 29.08 to 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.21 to 61.62 mm at f/1.7
to 2.8, with a half field of 29.08 to 2.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.21 | 1.7 | 29.08 | 0.65 | 19.88 | 6.96 | 6.07 |
| 2 | 16.22 | 2.6 | 7.88 | 13.24 | 7.29 | 2.67 | 10.36 |
| 3 | 61.62 | 2.8 | 2.08 | 19.73 | 0.8 | 8.76 | 4.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.028 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 21.29 | 4 | 1.60311 / 60.6 | element 2 |
| 3 | -37187.686 | 0.2 | air |  |
| 4 | 19.811 | 2.6 | 1.6968 / 55.5 | element 3 |
| 5 | 51.812 | d5 | air |  |
| 6 | 32.23 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 4.759 | 2.35 | air |  |
| 8 | -24.051 | 0.5 | 1.7725 / 49.6 | element 5 |
| 9 | 18.543 | 0.34 | air |  |
| 10 | 9.377 | 1.2 | 1.95906 / 17.5 | element 6 |
| 11 | 21.129 | d11 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | 18.373 | 1.6 | 1.7433 / 49.3 | element 7, asphere |
| 14 | -342.165 | 0.52 | air |  |
| 15 | 11.071 | 2 | 1.4971 / 81.6 | element 8, asphere |
| 16 | -26.997 | 0.12 | air |  |
| 17 | 18.211 | 0.5 | 1.84666 / 23.9 | element 9 |
| 18 | 8.561 | 2.01 | air |  |
| 19 | -10.177 | 1.2 | 1.48749 / 70.2 | element 10 |
| 20 | -8.592 | d20 | air |  |
| 21 | 19.233 | 1.8 | 1.804 / 46.6 | element 11 |
| 22 | -19.436 | 0.55 | 1.95906 / 17.5 | element 12 |
| 23 | -49.56 | d23 | air |  |
| 24 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.169407 | -1.34721E-05 | -3.98984E-06 | -6.77875E-09 |
| 15 | 0.0487468 | -3.00764E-04 | 5.41178E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.21 | mm | 0.0168 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.85 | mm | 0.0314 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.08 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 16.22 | mm | 0.0649 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.14 | mm | 0.0486 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 61.62 | mm | 0.246 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.05 | mm | 0.0308 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
