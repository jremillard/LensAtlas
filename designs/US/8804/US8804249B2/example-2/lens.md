# Zoom lens, 10 elements, 5.04 to 24.2 mm, f/1.85 to 2.85

- lens: US8804249B2/example-2
- source: US8804249B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 24.2
- f_number: 1.85 to 2.85
- half_field_deg: 37.61 to 9.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.04 to 24.2 mm at f/1.85 to
2.85, with a half field of 37.61 to 9.07 degrees. The table gives 3 positions.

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
| 1 | 5.04 | 1.85 | 37.61 | 0.3 | 19.72 | 3.5 | 4.7 |
| 2 | 10.7 | 2.24 | 20.21 | 5.57 | 8.15 | 4.44 | 7.68 |
| 3 | 24.2 | 2.85 | 9.07 | 12.98 | 1.8 | 8.05 | 10.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.131 | 0.65 | 1.94595 / 17.98 | element 1 |
| 2 | 18.303 | 2.45 | 1.83481 / 42.71 | element 2 |
| 3 | 103.98 | d3 | air |  |
| 4 | 48.744 | 0.4 | 1.91082 / 35.25 | element 3 |
| 5 | 6.739 | 3.85 | air |  |
| 6 | -19.902 | 0.4 | 1.91082 / 35.25 | element 4 |
| 7 | 33.143 | 0.1 | air |  |
| 8 | 17.537 | 1.8 | 1.94595 / 17.98 | element 5 |
| 9 | -64.614 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 7.7 | 2.37 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -56.358 | 0.1 | air | asphere |
| 13 | 13.167 | 2.09 | 1.71999 / 50.23 | element 7 |
| 14 | -19.231 | 0.4 | 1.76182 / 26.52 | element 8 |
| 15 | 5.673 | 1.55 | air |  |
| 16 | -83.333 | 0.85 | 1.497 / 81.54 | element 9 |
| 17 | -17.125 | d17 | air | asphere |
| 18 | 11.423 | 1.5 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 47.619 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.27878E-04 | -2.89838E-06 | 1.98668E-08 |
| 12 | 0 | 2.565E-04 | -5.47367E-06 | 1.01305E-07 |
| 17 | 0 | -6.63319E-05 | 6.86659E-06 | 7.38835E-07 |
| 18 | 0 | -7.92162E-05 | 9.75416E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 24.2 | mm | 0.0968 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
