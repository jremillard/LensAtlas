# Zoom lens, 10 elements, 5.03 to 24.2 mm, f/1.85 to 2.83

- lens: US10018813B2/example-5
- source: US10018813B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.03 to 24.2
- f_number: 1.85 to 2.83
- half_field_deg: 37.6 to 8.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 5 aspheric surfaces. The focal length is 5.03 to 24.2 mm at f/1.85 to
2.83, with a half field of 37.6 to 8.87 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.03 | 1.85 | 37.605 | 0.3 | 19.59 | 3.5 | 4.88 |
| 2 | 10.7 | 2.24 | 19.94 | 5.45 | 7.83 | 4.79 | 7.42 |
| 3 | 24.2 | 2.83 | 8.865 | 13.26 | 1.8 | 9.27 | 8.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.744 | 0.65 | 1.94595 / 17.98 | element 1 |
| 2 | 19.718 | 2.55 | 1.804 / 46.57 | element 2 |
| 3 | 250 | d3 | air |  |
| 4 | 65.024 | 0.4 | 1.91082 / 35.25 | element 3 |
| 5 | 7.193 | 3.78 | air |  |
| 6 | -17.8 | 0.4 | 1.8061 / 40.88 | element 4, asphere |
| 7 | 40.605 | 0.4 | air |  |
| 8 | 20.93 | 1.61 | 1.94595 / 17.98 | element 5 |
| 9 | -73.524 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.465 | 1.77 | 1.7432 / 49.34 | element 6, asphere |
| 12 | 140.514 | 0.81 | air | asphere |
| 13 | 9.005 | 1.94 | 1.83481 / 42.71 | element 7 |
| 14 | 583.497 | 0.4 | 1.84666 / 23.78 | element 8 |
| 15 | 5.444 | 1.12 | air |  |
| 16 | 26.539 | 0.91 | 1.497 / 81.54 | element 9 |
| 17 | -40.105 | d17 | air | asphere |
| 18 | 11.498 | 1.45 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 52.632 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -5.60812E-06 | 1.47467E-08 | -1.27786E-08 |
| 11 | 0 | -1.12422E-04 | -2.83973E-06 | 2.92981E-08 |
| 12 | 0 | 7.31733E-05 | -2.82801E-06 | 6.43179E-08 |
| 17 | 0 | 3.19602E-07 | 2.81612E-06 | 0 |
| 18 | 0 | -1.36174E-04 | 4.97578E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24.2 | mm | 0.0968 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
