# Zoom lens, 13 elements, 16.48 to 58.2 mm, f/2.85 to 3.99

- lens: US10018814B2/example-7
- source: US10018814B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 58.2
- f_number: 2.85 to 3.99
- half_field_deg: 40.8 to 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 13 elements and 5 aspheric surfaces. The focal length
is 16.48 to 58.2 mm at f/2.85 to 3.99, with a half field of 40.8 to 13.6 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.85 | 40.8 | 0.8 | 17.218 | 3.824 | 6.968 | 13.112 |
| 2 | 34.25 | 3.89 | 22.6 | 13.732 | 4.344 | 3 | 7.494 | 24.6 |
| 3 | 58.2 | 3.99 | 13.6 | 25 | 0.8 | 8.436 | 1.4 | 39.181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.79676 | 1.5 | 1.94594 / 18 | element 1 |
| 2 | 35.71919 | 8.259 | 1.72916 / 54.6 | element 2 |
| 3 | 168.44179 | d3 | air |  |
| 4 | 76.58634 | 1 | 1.83481 / 42.7 | element 3 |
| 5 | 11.93768 | 8.172 | air |  |
| 6 | -54.31728 | 1 | 1.72903 / 54 | element 4, asphere |
| 7 | 44.956 | 2.01 | air | asphere |
| 8 | 38.5034 | 1.96 | 1.94594 / 18 | element 5 |
| 9 | 296.58796 | d9 | air |  |
| 10 | 49.99513 | 2.935 | 1.72903 / 54 | element 6, asphere |
| 11 | -182.58975 | 1.8 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 16.31284 | 5.4 | 1.49782 / 82.6 | element 7 |
| 14 | 1195.9454 | 1 | 1.79504 / 28.7 | element 8 |
| 15 | 24.50722 | 1.6 | air |  |
| 16 | 125.06202 | 1.163 | 1.61881 / 63.9 | element 9, asphere |
| 17 | 16.61859 | 5.607 | 1.49782 / 82.6 | element 10 |
| 18 | -16.44266 | d18 | air |  |
| 19 | 26.2603 | 1.95 | 1.49782 / 82.6 | element 11 |
| 20 | 77.0745 | d20 | air |  |
| 21 | -278.32369 | 1 | 1.72903 / 54 | element 12 |
| 22 | 23.32173 | 2.4 | air | asphere |
| 23 | 28.41583 | 5 | 1.49782 / 82.6 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.02893E-05 | 1.52864E-07 | 2.23393E-11 | -1.0598E-11 |
| 7 | 0 | -5.2186E-05 | 2.50219E-07 | -1.77796E-09 | 0 |
| 10 | 0 | -8.87905E-06 | -4.22167E-08 | 4.77859E-11 | 1.70976E-13 |
| 16 | 0 | -4.52195E-05 | -6.85752E-08 | 7.76036E-10 | -8.98336E-12 |
| 22 | 0 | -3.30586E-06 | 5.77655E-09 | -7.26907E-10 | 1.01636E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.112 | mm | 0.0524 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 12.66 | mm | 0.253 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 34.25 | mm | 0.137 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.6 | mm | 0.0984 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.181 | mm | 0.157 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
