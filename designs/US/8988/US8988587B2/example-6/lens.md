# Zoom lens, 9 elements, 2.4 to 9.59 mm, f/1.24 to 2.37

- lens: US8988587B2/example-6
- source: US8988587B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.4 to 9.59
- f_number: 1.24 to 2.37
- half_field_deg: 80.07 to 17.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 2.4 to 9.59 mm at f/1.24
to 2.37, with a half field of 80.07 to 17.89 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.4 | 1.24 | 80.07 | 26.01 | 11.18 | 1.49 | 1.5 |
| 2 | 3.31 | 1.39 | 53.48 | 15.16 | 9.87 | 1.51 | 2.79 |
| 3 | 9.59 | 2.37 | 17.89 | 3.06 | 1.14 | 2.03 | 10.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.906 | 1.05 | 1.883 / 40.8 | element 1 |
| 2 | 12.484 | 6.71 | air |  |
| 3 | -123.365 | 0.95 | 1.883 / 40.8 | element 2 |
| 4 | 12.647 | 2.71 | air |  |
| 5 | 38.148 | 0.75 | 1.83481 / 42.7 | element 3 |
| 6 | 17.091 | 0.87 | air |  |
| 7 | 17.596 | 2.75 | 1.95906 / 17.5 | element 4 |
| 8 | 58.047 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 17.85 | 2.06 | 1.75501 / 51.2 | element 5, asphere |
| 11 | 110.345 | 0.23 | air | asphere |
| 12 | 12.368 | 3.93 | 1.62041 / 60.3 | element 6 |
| 13 | -33.898 | d13 | air |  |
| 14 | 15.259 | 0.6 | 1.95906 / 17.5 | element 7 |
| 15 | 6.7 | 1.55 | air |  |
| 16 | 13.445 | 1.91 | 1.54814 / 45.8 | element 8 |
| 17 | -27.509 | d17 | air |  |
| 18 | -14.227 | 0.65 | 1.84666 / 23.9 | element 9 |
| 19 | -13.556 | 1.23 | air |  |
| 20 | infinity | 2.24 | 1.51633 / 64.1 |  |
| 21 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 10 | -9.32495 | -5.41955E-06 | -1.08957E-06 | 8.95206E-09 |
| 11 | -850.367 | -1.00726E-05 | -7.76262E-07 | 8.00511E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.37 | mm | 0.0255 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 3.31 | mm | 0.0132 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.37 | mm | 0.0255 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 9.59 | mm | 0.0384 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.37 | mm | 0.0255 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
