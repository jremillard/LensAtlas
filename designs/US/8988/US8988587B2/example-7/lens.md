# Zoom lens, 9 elements, 2.33 to 10.49 mm, f/1.24 to 2.38

- lens: US8988587B2/example-7
- source: US8988587B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.33 to 10.49
- f_number: 1.24 to 2.38
- half_field_deg: 81.15 to 16.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 2.33 to 10.49 mm at f/1.24
to 2.38, with a half field of 81.15 to 16.71 degrees. The table gives 3 positions.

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
| 1 | 2.33 | 1.24 | 81.15 | 37.94 | 10.91 | 1.49 | 1.49 |
| 2 | 3.31 | 1.39 | 53.02 | 22.14 | 9.7 | 1.41 | 2.78 |
| 3 | 10.49 | 2.38 | 16.71 | 2.46 | 1.31 | 1.6 | 10.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.312 | 1.05 | 1.883 / 40.8 | element 1 |
| 2 | 18.318 | 4.88 | air |  |
| 3 | 57.452 | 0.95 | 1.883 / 40.8 | element 2 |
| 4 | 12.565 | 4.75 | air |  |
| 5 | 53.723 | 0.75 | 1.83481 / 42.7 | element 3 |
| 6 | 15.586 | 1.69 | air |  |
| 7 | 17.188 | 2.71 | 1.95906 / 17.5 | element 4 |
| 8 | 36.904 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 17.671 | 1.95 | 1.75501 / 51.2 | element 5, asphere |
| 11 | 91.869 | 0.23 | air | asphere |
| 12 | 12.75 | 3.3 | 1.6779 / 55.3 | element 6 |
| 13 | -43.497 | d13 | air |  |
| 14 | 17.819 | 0.6 | 1.95906 / 17.5 | element 7 |
| 15 | 7.154 | 1.55 | air |  |
| 16 | 27.292 | 1.43 | 1.762 / 40.1 | element 8 |
| 17 | -27.302 | d17 | air |  |
| 18 | 743.022 | 0.7 | 1.83481 / 42.7 | element 9 |
| 19 | -130.843 | 1.23 | air |  |
| 20 | infinity | 2.24 | 1.51633 / 64.1 |  |
| 21 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 10 | -13.5685 | -2.44519E-05 | -1.1781E-06 | -6.33616E-10 |
| 11 | -1243.56 | -3.72998E-05 | -7.74988E-07 | 3.77587E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.33 | mm | 0.00932 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.36 | mm | 0.0254 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 3.31 | mm | 0.0132 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.36 | mm | 0.0254 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 10.49 | mm | 0.042 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.36 | mm | 0.0254 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
