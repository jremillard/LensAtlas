# Zoom lens, 10 elements, 4.76 to 18.36 mm, f/1.85 to 2.72

- lens: US8804249B2/example-5
- source: US8804249B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 18.36
- f_number: 1.85 to 2.72
- half_field_deg: 40.23 to 11.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 4.76 to 18.36 mm at f/1.85 to
2.72, with a half field of 40.23 to 11.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 1.85 | 40.23 | 0.3 | 18.29 | 2.6 | 4.16 |
| 2 | 9.5 | 2.24 | 22.49 | 5.38 | 6.66 | 4.22 | 6.15 |
| 3 | 18.36 | 2.72 | 11.715 | 13.61 | 1 | 7.07 | 8.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.163 | 2.3 | 1.497 / 81.54 | element 1 |
| 2 | -131.721 | d2 | air |  |
| 3 | 156.85 | 0.4 | 1.883 / 40.76 | element 2 |
| 4 | 7.583 | 3.7 | air |  |
| 5 | -26.034 | 0.4 | 1.83481 / 42.71 | element 3 |
| 6 | 62.13 | 0.1 | air |  |
| 7 | 18.528 | 1.65 | 1.92286 / 18.9 | element 4 |
| 8 | -692.164 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.397 | 1.94 | 1.7432 / 49.29 | element 5, asphere |
| 11 | -68.383 | 0.1 | air | asphere |
| 12 | 10.119 | 1.86 | 1.883 / 40.76 | element 6 |
| 13 | -35.413 | 0.4 | 1.84666 / 23.78 | element 7 |
| 14 | 4.965 | 1.65 | air |  |
| 15 | -17.359 | 0.4 | 1.52518 / 61.1 | element 8 |
| 16 | 84.091 | 1.04 | 1.7432 / 49.29 | element 9 |
| 17 | -14.821 | d17 | air | asphere |
| 18 | 10.692 | 1.31 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 43.348 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.03129E-04 | -2.79476E-06 | -9.5195E-08 |
| 11 | 0 | 2.1225E-04 | -4.25624E-06 | 0 |
| 17 | 0 | -7.901E-05 | 7.01948E-06 | 0 |
| 18 | 0 | -1.55276E-04 | 1.37635E-06 | 8.00882E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.36 | mm | 0.0734 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
