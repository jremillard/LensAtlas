# Zoom lens, 9 elements, 5.17 to 24.38 mm, f/3.93 to 6.07

- lens: US8253845B2/example-4
- source: US8253845B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 24.38
- f_number: 3.93 to 6.07
- half_field_deg: 41.2 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 5.17 to 24.38 mm at f/3.93 to 6.07, with a
half field of 41.2 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.93 | 41.2 | 0.3 | 8.992 | 3.821 | 3.159 | -0.000101 |
| 2 | 11.23 | 4.65 | 19.05 | 5.559 | 2.859 | 3.665 | 5.919 | -0.000137 |
| 3 | 24.38 | 6.07 | 8.75 | 11.039 | 0.679 | 11.016 | 3.428 | -0.001823 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.0365 | 0.63 | 1.94595 / 17.98 | element 1 |
| 2 | 14.9504 | 2.31 | 1.83481 / 42.71 | element 2 |
| 3 | infinity | d3 | air |  |
| 4 | 248.513 | 0.54 | 1.90366 / 31.32 | element 3 |
| 5 | 4.7366 | 1.69 | air |  |
| 6 | infinity | 0.51 | 1.834 / 37.16 | element 4 |
| 7 | 9.174 | 0.1 | air |  |
| 8 | 6.8221 | 2 | 1.94595 / 17.98 | element 5 |
| 9 | 37.7298 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 3.5098 | 3.01 | 1.58313 / 59.38 | element 6 |
| 12 | -9.6664 | 0.5 | 1.92286 / 18.9 | element 7 |
| 13 | -2755795861.72 | 0.2 | air |  |
| 14 | 5 | 0.9 | 1.50957 / 56.38 | element 8, asphere |
| 15 | 2.9631 | d15 | air | asphere |
| 16 | 8.9999 | 1.85 | 1.62041 / 60.29 | element 9 |
| 17 | 40 | d17 | air |  |
| 18 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -3.87695823 | 1.7396482E-03 | -1.21414862E-02 | 3.0571209E-03 | -5.75353328E-03 | 1.4055522E-03 | 1.76925022E-03 | -1.59263111E-03 |
| 15 | -1.36193739 | 3.335564E-03 | -1.08618932E-02 | 1.16998038E-02 | -1.37564791E-02 | 5.99016548E-03 | 5.22434285E-04 | -1.32267356E-03 |

| surface | A10 |
|---|---|
| 14 | 3.55582903E-04 |
| 15 | 3.32171336E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 11.23 | mm | 0.0449 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 24.38 | mm | 0.0975 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
